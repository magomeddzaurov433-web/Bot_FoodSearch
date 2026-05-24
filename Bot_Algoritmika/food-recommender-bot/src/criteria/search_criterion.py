from typing import final

from src.criteria.base_criterion import BaseCriterion
from src.models import Dish


@final
class SearchCriterion(BaseCriterion):
    """Ищет совпадение по названию блюда."""

    def __init__(self, search_text: str) -> None:
        self.__search_text = search_text.strip().lower()

    def match(self, dish: Dish) -> bool:
        """Сравнивает строку поиска с названием блюда.

        Args:
            dish: Блюдо для сравнения.

        Returns:
            True при частичном совпадении названия.
        """
        return self.__search_text in dish.name.lower()
