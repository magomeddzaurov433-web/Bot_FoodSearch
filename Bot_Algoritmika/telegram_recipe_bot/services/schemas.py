"""DTO и структуры данных сервисного слоя."""

from dataclasses import dataclass, field


@dataclass(slots=True)
class ParsedCriteria:
    """Результат разбора пользовательской фразы на фильтры поиска."""

    search_text: str | None = None
    tastes: list[str] = field(default_factory=list)
    cuisine: str | None = None
    ingredients: list[str] = field(default_factory=list)

    def has_any_criteria(self) -> bool:
        """Проверяет, что пользователь указал хотя бы один полезный критерий."""
        return bool(self.search_text or self.tastes or self.cuisine or self.ingredients)


@dataclass(slots=True)
class RecipeDTO:
    """Плоская модель рецепта для отдачи в хендлеры без ORM-объектов."""

    id: int
    name: str
    cuisine: str
    tastes: str
    ingredients: str
