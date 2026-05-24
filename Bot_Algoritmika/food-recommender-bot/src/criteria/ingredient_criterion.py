from typing import List, final

from src.criteria.base_criterion import BaseCriterion
from src.models import Dish


@final
class IngredientCriterion(BaseCriterion):
    """Проверяет совпадение по ингредиентам."""

    def __init__(self, ingredients: List[str]) -> None:
        self.__ingredients = [
            ingredient.strip().lower() for ingredient in ingredients if ingredient.strip()
        ]

    def match(self, dish: Dish) -> bool:
        """Проверяет наличие хотя бы одного ингредиента.

        Args:
            dish: Блюдо для проверки.

        Returns:
            True, если найдено хотя бы одно совпадение ингредиента.
        """
        dish_ingredients = {ingredient.lower() for ingredient in dish.ingredients}
        return any(item in dish_ingredients for item in self.__ingredients)
