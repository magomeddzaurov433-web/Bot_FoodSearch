from typing import List, final

from src.criteria.base_criterion import BaseCriterion
from src.models import Dish


@final
class TasteCriterion(BaseCriterion):
    """Проверяет вкусовые характеристики блюда."""

    def __init__(self, tastes: List[str]) -> None:
        self.__tastes = [taste.strip().lower() for taste in tastes if taste.strip()]

    def match(self, dish: Dish) -> bool:
        """Проверяет пересечение вкусов пользователя и блюда.

        Args:
            dish: Блюдо для проверки.

        Returns:
            True, если найден хотя бы один общий вкус.
        """
        dish_tastes = {taste.lower() for taste in dish.tastes}
        return any(taste in dish_tastes for taste in self.__tastes)
