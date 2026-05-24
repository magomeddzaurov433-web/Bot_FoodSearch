from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class ProductOffer:
    marketplace: str
    title: str
    price: float
    url: str
    brand: Optional[str] = None
    currency: str = "RUB"
    confidence: float = 0.0


@dataclass(slots=True)
class SearchResult:
    best_offer: Optional[ProductOffer]
    exact_matches: list[ProductOffer]
    possible_matches: list[ProductOffer]
