from flask import Flask
from flask_cors import CORS
from . import config
from .storage.json_store import JsonShopStore, JsonPriceStore
from .routes import shops, prices


def create_app():
    app = Flask(__name__)
    CORS(app, origins=config.CORS_ORIGINS)

    if config.STORAGE_BACKEND == "json":
        app.config["shop_store"] = JsonShopStore(config.DATA_DIR)
        app.config["price_store"] = JsonPriceStore(config.DATA_DIR)

    app.register_blueprint(shops.bp)
    app.register_blueprint(prices.bp)

    return app


if __name__ == "__main__":
    import os
    app = create_app()
    port = int(os.environ.get("PORT", 5001))
    app.run(debug=True, port=port)
