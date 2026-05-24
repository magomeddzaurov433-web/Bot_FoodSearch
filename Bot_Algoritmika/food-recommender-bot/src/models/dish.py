from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class Dish:
    """Модель блюда с основными характеристиками."""

    name: str
    cuisine: str
    tastes: List[str]
    ingredients: List[str]
