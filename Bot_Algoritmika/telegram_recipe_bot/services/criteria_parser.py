"""Парсер текстовых сообщений пользователя в критерии поиска."""

import re

from core.errors import CriteriaParseError
from services.schemas import ParsedCriteria


class CriteriaParser:
    """Извлекает из свободного текста ключевые признаки блюда."""

    _taste_keywords = {
        "остр": "острый",
        "слад": "сладкий",
        "кисл": "кислый",
        "горь": "горький",
        "солон": "солоноватый",
        "прян": "пряный",
        "нежн": "нежный",
    }
    _cuisine_keywords = [
        "итальян",
        "тайск",
        "индий",
        "француз",
        "япон",
        "грузин",
        "европей",
    ]

    async def parse(self, text: str) -> ParsedCriteria:
        """Преобразует сообщение пользователя в структуру ParsedCriteria."""
        clean_text = text.strip().lower()
        if not clean_text:
            raise CriteriaParseError("Пустой запрос невозможно разобрать")

        criteria = ParsedCriteria()
        criteria.cuisine = self._extract_cuisine(clean_text)
        criteria.tastes = self._extract_tastes(clean_text)
        criteria.ingredients = self._extract_ingredients(clean_text)
        criteria.search_text = self._extract_search(clean_text, criteria)
        return criteria

    def _extract_cuisine(self, text: str) -> str | None:
        """Ищет упоминание типа кухни по словарю ключевых корней."""
        for root in self._cuisine_keywords:
            if root in text:
                if root == "итальян":
                    return "Итальянская"
                if root == "тайск":
                    return "Тайская"
                if root == "индий":
                    return "Индийская"
                if root == "француз":
                    return "Французская"
                if root == "япон":
                    return "Японская"
                if root == "грузин":
                    return "Грузинская"
                if root == "европей":
                    return "Европейская"
        return None

    def _extract_tastes(self, text: str) -> list[str]:
        """Находит вкусовые дескрипторы по префиксам слов."""
        found = []
        for root, normalized in self._taste_keywords.items():
            if root in text:
                found.append(normalized)
        return found

    def _extract_ingredients(self, text: str) -> list[str]:
        """Извлекает список ингредиентов после фраз-подсказок или по запятым."""
        match = re.search(r"(?:есть|ингредиент(?:ы)?|холодильнике)\s*[:\-]?\s*(.+)", text)
        if not match:
            return []

        raw = match.group(1)
        tokens = re.split(r",| и ", raw)
        ingredients = [token.strip(" .") for token in tokens if token.strip()]
        return ingredients

    def _extract_search(self, text: str, criteria: ParsedCriteria) -> str | None:
        """Записывает весь запрос как search_text, если явных тегов мало."""
        if criteria.cuisine or criteria.tastes or criteria.ingredients:
            return None

        cleaned = re.sub(r"^(хочу|давай|покажи|найди|посоветуй)\s+", "", text).strip()
        return cleaned or None
