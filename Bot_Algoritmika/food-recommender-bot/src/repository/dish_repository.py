import json
import logging
from pathlib import Path
from typing import List, final

from src.models import Dish
from src.repository.base_repository import BaseRepository


@final
class DishRepository(BaseRepository[Dish]):
    """Репозиторий блюд на базе JSON-файла."""

    def __init__(self, data_path: str) -> None:
        self.__logger = logging.getLogger(self.__class__.__name__)
        self.__data_path = Path(data_path)

    def get_all(self) -> List[Dish]:
        """Загружает все блюда из JSON-хранилища.

        Returns:
            Список объектов блюд.
        """
        if not self.__data_path.exists():
            self.__logger.warning("Файл с блюдами не найден: %s", self.__data_path)
            return []
        raw_data = self.__read_json()
        return [self.__map_item(item) for item in raw_data]

    def __read_json(self) -> List[dict]:
        with self.__data_path.open("r", encoding="utf-8") as file:
            payload = json.load(file)
        return payload if isinstance(payload, list) else []

    def __map_item(self, item: dict) -> Dish:
        return Dish(
            name=str(item.get("name", "")),
            cuisine=str(item.get("cuisine", "")),
            tastes=[str(value) for value in item.get("tastes", [])],
            ingredients=[str(value) for value in item.get("ingredients", [])],
        )
