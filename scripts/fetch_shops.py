"""
Fetch coffee shops near Long Island City, NY from OpenStreetMap (Overpass API).
Posts results to the backend API. Price scraping is handled separately.

Usage:
    python scripts/fetch_shops.py [--api-url http://localhost:5001]
"""
import argparse
import math
import re
import sys
import requests

# Long Island City, NY
CENTER_LAT = 40.7425
CENTER_LNG = -73.9232
RADIUS_METERS = 8047  # 5 miles

OVERPASS_URL = "https://overpass-api.de/api/interpreter"
OVERPASS_QUERY = f"""
[out:json][timeout:60];
(
  node["amenity"="cafe"](around:{RADIUS_METERS},{CENTER_LAT},{CENTER_LNG});
  way["amenity"="cafe"](around:{RADIUS_METERS},{CENTER_LAT},{CENTER_LNG});
);
out center tags;
"""

# Keywords that indicate a place is primarily a coffee shop
COFFEE_KEYWORDS = {
    "coffee", "espresso", "cafe", "café", "roaster", "roasters",
    "latte", "cappuccino", "brew", "beans", "grind",
}

# Keywords that indicate a place is NOT primarily a coffee shop
EXCLUDE_KEYWORDS = {
    "bagel", "pizza", "sushi", "deli", "donut", "doughnut", "knish",
    "bakery", "noodle", "taco", "burrito", "burger", "grill", "bar",
    "pub", "wine", "beer", "juice", "smoothie", "ice cream", "gelato",
    "bubble tea", "boba", "ramen", "poke", "salad", "sandwich",
}

# Major coffee chains to always include (one entry each)
COFFEE_CHAINS = {
    "starbucks", "dunkin", "peet's", "blue bottle", "la colombe",
    "think coffee", "joe coffee", "birch coffee", "gregorys coffee",
    "gregory coffee", "blank street", "sweetleaf", "partners coffee",
    "oslo coffee", "9th st espresso", "ninth street espresso",
    "black fox coffee", "maman", "le pain quotidien",
}


def is_coffee_shop(name, tags):
    """Determine if an OSM cafe entry is primarily a coffee shop."""
    name_lower = name.lower()
    cuisine = tags.get("cuisine", "").lower()
    description = tags.get("description", "").lower()
    all_text = f"{name_lower} {cuisine} {description}"

    # Always include known coffee chains
    for chain in COFFEE_CHAINS:
        if chain in name_lower:
            return True

    # Exclude if name contains non-coffee keywords
    for kw in EXCLUDE_KEYWORDS:
        if kw in name_lower:
            return False

    # Include if cuisine tag mentions coffee
    if cuisine:
        if "coffee" in cuisine or "cafe" in cuisine:
            return True
        # Exclude if cuisine is explicitly non-coffee
        if any(kw in cuisine for kw in EXCLUDE_KEYWORDS):
            return False

    # Include if name or description contains coffee keywords
    for kw in COFFEE_KEYWORDS:
        if kw in all_text:
            return True

    # Default: include cafes without strong non-coffee signals
    # (OSM amenity=cafe is already a reasonable filter)
    return True


def fetch_overpass_cafes():
    """Query Overpass API for cafes near LIC."""
    print("Querying Overpass API for coffee shops...")
    resp = requests.post(OVERPASS_URL, data={"data": OVERPASS_QUERY}, timeout=90)
    resp.raise_for_status()
    elements = resp.json().get("elements", [])
    print(f"  Found {len(elements)} raw cafe results from Overpass")

    cafes = []
    skipped = 0
    for el in elements:
        tags = el.get("tags", {})
        name = tags.get("name")
        if not name:
            continue

        if not is_coffee_shop(name, tags):
            skipped += 1
            continue

        lat = el.get("lat") or el.get("center", {}).get("lat")
        lng = el.get("lon") or el.get("center", {}).get("lon")
        if not lat or not lng:
            continue

        # Build address from OSM tags
        housenumber = tags.get("addr:housenumber", "")
        street = tags.get("addr:street", "")
        city = tags.get("addr:city", "")
        state = tags.get("addr:state", "NY")
        postcode = tags.get("addr:postcode", "")

        parts = []
        if housenumber and street:
            parts.append(f"{housenumber} {street}")
        elif street:
            parts.append(street)
        if city:
            parts.append(city)
        if state:
            parts.append(state)
        if postcode:
            parts.append(postcode)
        address = ", ".join(parts) if parts else f"Near {lat:.4f}, {lng:.4f}"

        cafes.append({
            "name": name.strip(),
            "address": address,
            "lat": round(lat, 6),
            "lng": round(lng, 6),
        })

    print(f"  Filtered out {skipped} non-coffee establishments")

    # Deduplicate: same name within ~100 meters
    deduped = []
    for cafe in cafes:
        is_dup = False
        for existing in deduped:
            if cafe["name"].lower() == existing["name"].lower():
                dist = _haversine(cafe["lat"], cafe["lng"], existing["lat"], existing["lng"])
                if dist < 100:
                    is_dup = True
                    break
        if not is_dup:
            deduped.append(cafe)

    print(f"  After dedup: {len(deduped)} unique coffee shops")
    return deduped


def _haversine(lat1, lon1, lat2, lon2):
    """Distance in meters between two lat/lng points."""
    R = 6371000
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlam = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlam / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def get_existing_shops(api_url):
    """Fetch all existing shops from the backend."""
    resp = requests.get(f"{api_url}/api/v1/shops", timeout=10)
    resp.raise_for_status()
    return {shop["name"].lower(): shop for shop in resp.json()}


def post_shop(api_url, shop_data):
    """Create a new shop via the backend API."""
    resp = requests.post(f"{api_url}/api/v1/shops", json=shop_data, timeout=10)
    resp.raise_for_status()
    return resp.json()


def main():
    parser = argparse.ArgumentParser(description="Fetch coffee shops near LIC, NY")
    parser.add_argument("--api-url", default="http://localhost:5001", help="Backend API URL")
    args = parser.parse_args()

    # Step 1: Fetch cafes from Overpass
    cafes = fetch_overpass_cafes()
    if not cafes:
        print("No coffee shops found. Exiting.")
        sys.exit(1)

    # Step 2: Get existing shops to avoid duplicates
    existing = get_existing_shops(args.api_url)
    print(f"  {len(existing)} shops already in database")

    # Step 3: Create shops
    shops_added = 0
    shops_skipped = 0

    for cafe in cafes:
        name_lower = cafe["name"].lower()

        if name_lower in existing:
            shops_skipped += 1
        else:
            post_shop(args.api_url, cafe)
            existing[name_lower] = cafe
            shops_added += 1
            print(f"  [new] {cafe['name']} — {cafe['address']}")

    print(f"\nDone! {shops_added} new shops added, {shops_skipped} already existed.")
    print(f"Total shops in database: {len(existing)}")
    print("\nNote: Run price scraping separately to add flat white prices.")


if __name__ == "__main__":
    main()
