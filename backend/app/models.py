from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from uuid import uuid4
from typing import Optional


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _new_id() -> str:
    return str(uuid4())


@dataclass
class CoffeeShop:
    name: str
    address: str
    lat: float
    lng: float
    id: str = field(default_factory=_new_id)
    google_place_id: Optional[str] = None
    created_at: str = field(default_factory=_now_iso)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "CoffeeShop":
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


@dataclass
class PriceEntry:
    shop_id: str
    price: float
    id: str = field(default_factory=_new_id)
    currency: str = "AUD"
    date: str = field(default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    source: str = "manual"
    submitted_by: Optional[str] = None
    created_at: str = field(default_factory=_now_iso)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "PriceEntry":
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
