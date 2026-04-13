import json
import os
from typing import List, Optional
from filelock import FileLock
from .base import ShopStore, PriceStore
from ..models import CoffeeShop, PriceEntry


class JsonShopStore(ShopStore):
    def __init__(self, data_dir: str):
        self._path = os.path.join(data_dir, "shops.json")
        self._lock = FileLock(self._path + ".lock")
        if not os.path.exists(self._path):
            self._write([])

    def _read(self) -> List[dict]:
        with self._lock:
            with open(self._path, "r") as f:
                return json.load(f)

    def _write(self, data: List[dict]):
        with self._lock:
            with open(self._path, "w") as f:
                json.dump(data, f, indent=2)

    def list_shops(self, query: Optional[str] = None) -> List[dict]:
        shops = self._read()
        if query:
            q = query.lower()
            shops = [s for s in shops if q in s["name"].lower() or q in s["address"].lower()]
        return shops

    def get_shop(self, shop_id: str) -> Optional[dict]:
        for shop in self._read():
            if shop["id"] == shop_id:
                return shop
        return None

    def create_shop(self, data: dict) -> dict:
        shop = CoffeeShop(**data)
        shops = self._read()
        shops.append(shop.to_dict())
        self._write(shops)
        return shop.to_dict()

    def update_shop(self, shop_id: str, data: dict) -> Optional[dict]:
        shops = self._read()
        for i, shop in enumerate(shops):
            if shop["id"] == shop_id:
                shop.update({k: v for k, v in data.items() if k != "id"})
                shops[i] = shop
                self._write(shops)
                return shop
        return None

    def delete_shop(self, shop_id: str) -> bool:
        shops = self._read()
        filtered = [s for s in shops if s["id"] != shop_id]
        if len(filtered) == len(shops):
            return False
        self._write(filtered)
        return True


class JsonPriceStore(PriceStore):
    def __init__(self, data_dir: str):
        self._path = os.path.join(data_dir, "prices.json")
        self._lock = FileLock(self._path + ".lock")
        if not os.path.exists(self._path):
            self._write([])

    def _read(self) -> List[dict]:
        with self._lock:
            with open(self._path, "r") as f:
                return json.load(f)

    def _write(self, data: List[dict]):
        with self._lock:
            with open(self._path, "w") as f:
                json.dump(data, f, indent=2)

    def list_prices(self, shop_id: str) -> List[dict]:
        prices = self._read()
        shop_prices = [p for p in prices if p["shop_id"] == shop_id]
        shop_prices.sort(key=lambda p: p["date"], reverse=True)
        return shop_prices

    def add_price(self, shop_id: str, data: dict) -> dict:
        entry = PriceEntry(shop_id=shop_id, **data)
        prices = self._read()
        prices.append(entry.to_dict())
        self._write(prices)
        return entry.to_dict()

    def latest_prices(self) -> List[dict]:
        prices = self._read()
        latest = {}
        for p in prices:
            sid = p["shop_id"]
            if sid not in latest or p["date"] > latest[sid]["date"]:
                latest[sid] = p
        return list(latest.values())
