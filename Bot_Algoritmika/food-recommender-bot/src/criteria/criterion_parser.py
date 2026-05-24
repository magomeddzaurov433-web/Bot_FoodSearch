import logging
from typing import List, final

from src.models import UserPreferences


@final
class CriterionParser:
    """Парсит свободный текст пользователя в структурированные критерии."""

    def __init__(self) -> None:
        self.__logger = logging.getLogger(self.__class__.__name__)
        self.__taste_keywords = {"острое", "сладкое", "соленое", "солёное", "горькое", "кислое"}
        self.__cuisine_keywords = {
            "итальянская",
            "японская",
            "грузинская",
            "русская",
            "французская",
            "мексиканская",
        }

    def parse(self, text: str) -> UserPreferences:
        """Выделяет критерии из пользовательского сообщения.

        Args:
            text: Текст от пользователя.

        Returns:
            Объект с заполненными пользовательскими предпочтениями.
        """
        lowered = text.lower().strip()
        tastes = self.__extract_tastes(lowered)
        cuisine = self.__extract_cuisine(lowered)
        ingredients = self.__extract_ingredients(lowered)
        search_text = self.__extract_search_text(lowered, tastes, cuisine, ingredients)
        self.__logger.info("Критерии распознаны из сообщения пользователя")
        return UserPreferences(search_text=search_text, tastes=tastes, cuisine=cuisine, ingredients=ingredients)

    def __extract_tastes(self, text: str) -> List[str]:
        return [keyword for keyword in self.__taste_keywords if keyword in text]

    def __extract_cuisine(self, text: str) -> str | None:
        for keyword in self.__cuisine_keywords:
            if keyword in text:
                return keyword
        return None

    def __extract_ingredients(self, text: str) -> List[str]:
        if "," in text:
            return [part.strip() for part in text.split(",") if part.strip()]
        if "ингредиенты:" in text:
            raw = text.split("ингредиенты:", maxsplit=1)[1]
            return [part.strip() for part in raw.split() if part.strip()]
        return []

    def __extract_search_text(
        self,
        text: str,
        tastes: List[str],
        cuisine: str | None,
        ingredients: List[str],
    ) -> str | None:
        if not text:
            return None
        for taste in tastes:
            text = text.replace(taste, "").strip()
        if cuisine:
            text = text.replace(cuisine, "").strip()
        for ingredient in ingredients:
            text = text.replace(ingredient, "").strip()
        return text if text else None
