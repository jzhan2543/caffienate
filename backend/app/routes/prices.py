from flask import Blueprint, request, jsonify, current_app

bp = Blueprint("prices", __name__)


@bp.route("/api/v1/shops/<shop_id>/prices", methods=["GET"])
def list_prices(shop_id):
    store = current_app.config["price_store"]
    prices = store.list_prices(shop_id)
    return jsonify(prices)


@bp.route("/api/v1/shops/<shop_id>/prices", methods=["POST"])
def add_price(shop_id):
    shop_store = current_app.config["shop_store"]
    if not shop_store.get_shop(shop_id):
        return jsonify({"error": "Shop not found"}), 404

    price_store = current_app.config["price_store"]
    data = request.get_json()
    if not data or "price" not in data:
        return jsonify({"error": "Price is required"}), 400

    price = data["price"]
    if not isinstance(price, (int, float)) or price <= 0 or price > 50:
        return jsonify({"error": "Price must be between 0 and 50"}), 400

    entry = price_store.add_price(shop_id, data)
    return jsonify(entry), 201


@bp.route("/api/v1/prices/latest", methods=["GET"])
def latest_prices():
    price_store = current_app.config["price_store"]
    shop_store = current_app.config["shop_store"]

    prices = price_store.latest_prices()
    result = []
    for p in prices:
        shop = shop_store.get_shop(p["shop_id"])
        if shop:
            result.append({**shop, "latest_price": p})
    result.sort(key=lambda x: x["latest_price"]["price"])
    return jsonify(result)
