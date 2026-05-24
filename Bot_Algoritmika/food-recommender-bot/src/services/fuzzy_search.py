from typing import List, final

from rapidfuzz import process


@final
class FuzzySearch:
    """Выполняет нечёткий поиск по названиям блюд."""

    def suggest(self, query: str, choices: List[str], limit: int = 5) -> List[str]:
        """Возвращает ближайшие варианты по строке запроса.

        Args:
            query: Пользовательский запрос.
            choices: Возможные варианты для сравнения.
            limit: Ограничение на количество подсказок.

        Returns:
            Список ближайших совпадений.
        """
        if not query or not choices:
            return []
        matches = process.extract(query, choices, limit=limit)
        return [match[0] for match in matches]
