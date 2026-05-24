from __future__ import annotations

import asyncio
import hashlib
import time
from collections.abc import Iterable

from bot.formatters import render_fallback, render_result
from bot.marketplaces import MarketplaceClient
from bot.matcher import rank_offers
from bot.models import ProductOffer, SearchResult


class InMemoryCache:
    def __init__(self, ttl_seconds: int = 3600) -> None:
        self.ttl_seconds = ttl_seconds
        self._store: dict[str, tuple[float, list[ProductOffer]]] = {}

    def get(self, key: str) -> list[ProductOffer] | None:
        value = self._store.get(key)
        if value is None:
            return None
        created_at, payload = value
        if time.time() - created_at > self.ttl_seconds:
            self._store.pop(key, None)
            return None
        return payload

    def set(self, key: str, payload: list[ProductOffer]) -> None:
        self._store[key] = (time.time(), payload)


class SearchService:
    def __init__(self, clients: Iterable[MarketplaceClient], cache_ttl_seconds: int = 3600) -> None:
        self.clients = list(clients)
        self.cache = InMemoryCache(ttl_seconds=cache_ttl_seconds)

    @staticmethod
    def _cache_key(query: str) -> str:
        return hashlib.sha256(query.encode("utf-8")).hexdigest()

    async def search(self, query: str) -> list[ProductOffer]:
        cache_key = self._cache_key(query)
        cached = self.cache.get(cache_key)
        if cached is not None:
            return cached

        tasks = [client.search(query) for client in self.clients]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        offers: list[ProductOffer] = []
        for item in results:
            if isinstance(item, Exception):
                continue
            offers.extend(item)

        self.cache.set(cache_key, offers)
        return offers

    async def build_user_response(self, query: str) -> str:
        ranked = await self.search_ranked(query)
        return self.render_response(query=query, ranked=ranked)

    def render_response(self, query: str, ranked: SearchResult) -> str:
        if not ranked.exact_matches and not ranked.possible_matches:
            return self._fallback_message(query)
        return render_result(query, ranked)

    async def search_ranked(self, query: str) -> SearchResult:
        offers = await self.search(query)
        if not offers:
            return SearchResult(best_offer=None, exact_matches=[], possible_matches=[])
        return rank_offers(query, offers)

    def _fallback_message(self, query: str) -> str:
        links = [f"{client.name}: {client.manual_search_url(query)}" for client in self.clients]
        return render_fallback(query, links)
