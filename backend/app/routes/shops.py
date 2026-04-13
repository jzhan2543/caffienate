from flask import Blueprint, request, jsonify, current_app

bp = Blueprint("shops", __name__, url_prefix="/api/v1/shops")


@bp.route("", methods=["GET"])
def list_shops():
    store = current_app.config["shop_store"]
    query = request.args.get("q")
    shops = store.list_shops(query=query)
    return jsonify(shops)


@bp.route("/<shop_id>", methods=["GET"])
def get_shop(shop_id):
    store = current_app.config["shop_store"]
    shop = store.get_shop(shop_id)
    if not shop:
        return jsonify({"error": "Shop not found"}), 404
    return jsonify(shop)


@bp.route("", methods=["POST"])
def create_shop():
    store = current_app.config["shop_store"]
    data = request.get_json()
    if not data or not data.get("name"):
        return jsonify({"error": "Name is required"}), 400
    shop = store.create_shop(data)
    return jsonify(shop), 201


@bp.route("/<shop_id>", methods=["PUT"])
def update_shop(shop_id):
    store = current_app.config["shop_store"]
    data = request.get_json()
    shop = store.update_shop(shop_id, data)
    if not shop:
        return jsonify({"error": "Shop not found"}), 404
    return jsonify(shop)


@bp.route("/<shop_id>", methods=["DELETE"])
def delete_shop(shop_id):
    store = current_app.config["shop_store"]
    if not store.delete_shop(shop_id):
        return jsonify({"error": "Shop not found"}), 404
    return "", 204
