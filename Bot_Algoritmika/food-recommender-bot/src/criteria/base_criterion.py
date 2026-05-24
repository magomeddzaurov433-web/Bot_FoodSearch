from abc import ABC, abstractmethod

from src.models import Dish


class BaseCriterion(ABC):
    """Базовый контракт для любого критерия совпадения."""

    @abstractmethod
    def match(self, dish: Dish) -> bool:
        """Проверяет, соответствует ли блюдо критерию.

        Args:
            dish: Блюдо для проверки.

        Returns:
            True, если совпадение найдено, иначе False.
        """
