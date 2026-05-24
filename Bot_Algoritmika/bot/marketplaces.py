from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import quote_plus

from bot.models import ProductOffer


@dataclass(slots=True)
class MarketplacePolicy:
    name: str
    legal_mode: str
    notes: str


class MarketplaceClient:
    name: str = "unknown"
    legal_mode: str = "unknown"

    async def search(self, query: str) -> list[ProductOffer]:
        raise NotImplementedError

    def manual_search_url(self, query: str) -> str:
        raise NotImplementedError


class MockAmazonClient(MarketplaceClient):
    name = "Amazon"
    legal_mode = "Официальный API/партнерская программа"

    async def search(self, query: str) -> list[ProductOffer]:
        # MVP-заглушка: в проде заменить на Product Advertising API.
        return [
            ProductOffer(
                marketplace=self.name,
                title=f"{query} by Amazon Basics",
                price=1999.0,
                url="https://www.amazon.com/dp/B0EXAMPLE1",
                brand="Amazon Basics",
                currency="RUB",
            ),
            ProductOffer(
                marketplace=self.name,
                title=f"{query} Pro Edition",
                price=2599.0,
                url="https://www.amazon.com/dp/B0EXAMPLE2",
                brand="ExampleBrand",
                currency="RUB",
            ),
        ]

    def manual_search_url(self, query: str) -> str:
        return f"https://www.amazon.com/s?k={quote_plus(query)}"


class MockOzonClient(MarketplaceClient):
    name = "Ozon"
    legal_mode = "Только разрешенные API/фиды"

    async def search(self, query: str) -> list[ProductOffer]:
        return [
            ProductOffer(
                marketplace=self.name,
                title=f"{query} Original",
                price=1870.0 if len(query) % 2 else 1790.0,
                url=f"https://www.ozon.ru/search/?text={quote_plus(query)}",
                brand="ExampleBrand",
                currency="RUB",
            )
        ]

    def manual_search_url(self, query: str) -> str:
        return f"https://www.ozon.ru/search/?text={quote_plus(query)}"


class MockWildberriesClient(MarketplaceClient):
    name = "Wildberries"
    legal_mode = "Только разрешенные API/фиды"

    async def search(self, query: str) -> list[ProductOffer]:
        return [
            ProductOffer(
                marketplace=self.name,
                title=f"{query} 500ml",
                price=1749.0 if len(query) % 3 else 1699.0,
                url=f"https://www.wildberries.ru/catalog/0/search.aspx?search={quote_plus(query)}",
                brand="WB Partner",
                currency="RUB",
            )
        ]

    def manual_search_url(self, query: str) -> str:
        return f"https://www.wildberries.ru/catalog/0/search.aspx?search={quote_plus(query)}"


POLICIES: list[MarketplacePolicy] = [
    MarketplacePolicy(
        name="Amazon",
        legal_mode="Официальный API/партнерская программа",
        notes="Рекомендуется Product Advertising API + affiliate ключи.",
    ),
    MarketplacePolicy(
        name="Ozon",
        legal_mode="Только разрешенные API/фиды",
        notes="Проверить текущие ToS и доступные партнерские интеграции.",
    ),
    MarketplacePolicy(
        name="Wildberries",
        legal_mode="Только разрешенные API/фиды",
        notes="Проверить актуальные ограничения на витринные данные.",
    ),
]
