from abc import ABC, abstractmethod
from typing import List, Optional


class ShopStore(ABC):
    @abstractmethod
    def list_shops(self, query: Optional[str] = None) -> List[dict]:
        ...

    @abstractmethod
    def get_shop(self, shop_id: str) -> Optional[dict]:
        ...

    @abstractmethod
    def create_shop(self, data: dict) -> dict:
        ...

    @abstractmethod
    def update_shop(self, shop_id: str, data: dict) -> Optional[dict]:
        ...

    @abstractmethod
    def delete_shop(self, shop_id: str) -> bool:
        ...


class PriceStore(ABC):
    @abstractmethod
    def list_prices(self, shop_id: str) -> List[dict]:
        ...

    @abstractmethod
    def add_price(self, shop_id: str, data: dict) -> dict:
        ...

    @abstractmethod
    def latest_prices(self) -> List[dict]:
        ...
