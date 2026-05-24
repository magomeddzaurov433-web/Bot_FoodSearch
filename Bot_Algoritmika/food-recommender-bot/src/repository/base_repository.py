from abc import ABC, abstractmethod
from typing import Generic, List, TypeVar

T = TypeVar("T")


class BaseRepository(ABC, Generic[T]):
    """Базовый типизированный репозиторий."""

    @abstractmethod
    def get_all(self) -> List[T]:
        """Возвращает все сущности из хранилища.

        Returns:
            Список сущностей.
        """
