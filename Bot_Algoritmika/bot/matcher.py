from __future__ import annotations

import re

from rapidfuzz import fuzz

from bot.models import ProductOffer, SearchResult


def _normalize(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Zа-яА-Я0-9 ]+", " ", text).lower()
    return re.sub(r"\s+", " ", cleaned).strip()


def score_offer(query: str, offer: ProductOffer) -> float:
    normalized_query = _normalize(query)
    normalized_title = _normalize(offer.title)
    if not normalized_query or not normalized_title:
        return 0.0

    title_score = fuzz.token_set_ratio(normalized_query, normalized_title)
    brand_bonus = 0.0
    if offer.brand and _normalize(offer.brand) in normalized_query:
        brand_bonus = 7.5

    return min(100.0, float(title_score) + brand_bonus)


def rank_offers(query: str, offers: list[ProductOffer]) -> SearchResult:
    scored: list[ProductOffer] = []
    for offer in offers:
        confidence = score_offer(query, offer)
        scored.append(
            ProductOffer(
                marketplace=offer.marketplace,
                title=offer.title,
                price=offer.price,
                url=offer.url,
                brand=offer.brand,
                currency=offer.currency,
                confidence=confidence,
            )
        )

    exact_matches = [offer for offer in scored if offer.confidence >= 90.0]
    possible_matches = [offer for offer in scored if 65.0 <= offer.confidence < 90.0]
    exact_matches.sort(key=lambda x: x.price)
    possible_matches.sort(key=lambda x: x.confidence, reverse=True)

    best_offer = exact_matches[0] if exact_matches else None
    return SearchResult(
        best_offer=best_offer,
        exact_matches=exact_matches,
        possible_matches=possible_matches[:3],
    )
