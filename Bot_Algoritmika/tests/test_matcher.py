from bot.matcher import rank_offers
from bot.models import ProductOffer


def test_rank_offers_picks_cheapest_exact() -> None:
    offers = [
        ProductOffer("A", "Samsung Galaxy S24 256gb", 70000, "https://a.com", "Samsung"),
        ProductOffer("B", "Samsung Galaxy S24 256gb", 68000, "https://b.com", "Samsung"),
        ProductOffer("C", "Case for Samsung", 1000, "https://c.com", "CaseCo"),
    ]
    ranked = rank_offers("Samsung Galaxy S24 256gb", offers)
    assert ranked.best_offer is not None
    assert ranked.best_offer.marketplace == "B"
