from typing import final

from src.criteria.base_criterion import BaseCriterion
from src.models import Dish


@final
class CuisineCriterion(BaseCriterion):
    """Проверяет соответствие национальной кухни."""

    def __init__(self, cuisine: str) -> None:
        self.__cuisine = cuisine.strip().lower()

    def match(self, dish: Dish) -> bool:
        """Сверяет кухню блюда и пользовательский запрос.

        Args:
            dish: Блюдо для проверки.

        Returns:
            True, если кухня совпадает частично или полностью.
        """
        return self.__cuisine in dish.cuisine.lower()
