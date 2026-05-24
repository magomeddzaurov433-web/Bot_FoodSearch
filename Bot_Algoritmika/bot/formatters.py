from __future__ import annotations

from bot.models import ProductOffer, SearchResult
from bot.security import is_safe_link


def render_result(query: str, ranked: SearchResult) -> str:
    lines: list[str] = [f"Запрос: {query}"]
    if ranked.best_offer:
        best = ranked.best_offer
        lines.extend(
            [
                "",
                "Где дешевле всего:",
                f"- Площадка: {best.marketplace}",
                f"- Цена: {best.price:.2f} {best.currency}",
                f"- Товар: {best.title}",
                f"- Ссылка: {best.url}",
            ]
        )

    if ranked.exact_matches:
        lines.append("")
        lines.append("Сравнение по площадкам:")
        for offer in ranked.exact_matches[:5]:
            lines.append(_render_offer_line(offer))
    else:
        lines.extend(["", "Точного совпадения не найдено."])

    if ranked.possible_matches:
        lines.extend(["", "Возможное совпадение (топ-3):"])
        for offer in ranked.possible_matches:
            lines.append(_render_offer_line(offer))

    response = "\n".join(lines)
    # Telegram message hard limit is 4096 chars.
    return response[:3900]


def render_fallback(query: str, links: list[str]) -> str:
    lines = [
        "Часть источников сейчас недоступна или ограничила запросы.",
        f"Ручной поиск по запросу: {query}",
        *[f"- {item}" for item in links],
    ]
    return "\n".join(lines)


def _render_offer_line(offer: ProductOffer) -> str:
    brand = f"{offer.brand}, " if offer.brand else ""
    safe_url = offer.url if is_safe_link(offer.url) else "ссылка недоступна"
    return (
        f"- {offer.marketplace}: {offer.price:.2f} {offer.currency} | "
        f"{brand}{offer.title} | {safe_url}"
    )
