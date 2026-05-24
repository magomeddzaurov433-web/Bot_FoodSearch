from typing import List, final

from src.criteria import BaseCriterion
from src.models import Dish


@final
class CriterionMatcher:
    """Применяет набор критериев к конкретному блюду."""

    def match(self, dish: Dish, criteria: List[BaseCriterion]) -> bool:
        """Проверяет блюдо по принципу совпадения любого критерия.

        Args:
            dish: Блюдо для проверки.
            criteria: Список критериев.

        Returns:
            True, если совпал хотя бы один критерий.
        """
        if not criteria:
            return False
        return any(criterion.match(dish) for criterion in criteria)
