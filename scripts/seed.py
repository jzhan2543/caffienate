"""Seed the JSON data files with sample coffee shops and prices."""
import json
import os
import sys
from uuid import uuid4
from datetime import datetime, timezone, timedelta

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "backend", "data")

SHOPS = [
    {"name": "The Grounds of Alexandria", "address": "7A/2 Huntley St, Alexandria NSW 2015", "lat": -33.9100, "lng": 151.1950},
    {"name": "Single O", "address": "60-64 Reservoir St, Surry Hills NSW 2010", "lat": -33.8830, "lng": 151.2110},
    {"name": "Mecca Coffee", "address": "67 King St, Sydney NSW 2000", "lat": -33.8690, "lng": 151.2070},
    {"name": "Artificer", "address": "547 Bourke St, Surry Hills NSW 2010", "lat": -33.8850, "lng": 151.2130},
    {"name": "Edition Coffee Roasters", "address": "60 Darlinghurst Rd, Darlinghurst NSW 2010", "lat": -33.8760, "lng": 151.2220},
    {"name": "Paramount Coffee Project", "address": "80 Commonwealth St, Surry Hills NSW 2010", "lat": -33.8820, "lng": 151.2100},
    {"name": "Reuben Hills", "address": "61 Albion St, Surry Hills NSW 2010", "lat": -33.8840, "lng": 151.2090},
    {"name": "Stitch Coffee", "address": "21 Market St, Sydney NSW 2000", "lat": -33.8710, "lng": 151.2060},
]

PRICES = [5.00, 5.50, 4.80, 5.20, 5.50, 5.00, 4.50, 5.30]

def seed():
    now = datetime.now(timezone.utc)
    shops = []
    prices = []

    for i, s in enumerate(SHOPS):
        shop_id = str(uuid4())
        shops.append({
            "id": shop_id,
            "name": s["name"],
            "address": s["address"],
            "lat": s["lat"],
            "lng": s["lng"],
            "google_place_id": None,
            "created_at": now.isoformat()
        })
        # Add 3 price entries over the past month
        for j in range(3):
            date = (now - timedelta(days=j * 10)).strftime("%Y-%m-%d")
            variation = (j - 1) * 0.20  # slight price variation
            prices.append({
                "id": str(uuid4()),
                "shop_id": shop_id,
                "price": round(PRICES[i] + variation, 2),
                "currency": "AUD",
                "date": date,
                "source": "manual",
                "submitted_by": "seed",
                "created_at": now.isoformat()
            })

    with open(os.path.join(DATA_DIR, "shops.json"), "w") as f:
        json.dump(shops, f, indent=2)
    with open(os.path.join(DATA_DIR, "prices.json"), "w") as f:
        json.dump(prices, f, indent=2)

    print(f"Seeded {len(shops)} shops and {len(prices)} price entries.")

if __name__ == "__main__":
    seed()
