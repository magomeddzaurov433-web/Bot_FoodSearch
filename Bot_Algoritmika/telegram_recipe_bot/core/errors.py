"""Набор доменных и инфраструктурных исключений."""


class AppError(Exception):
    """Базовый тип ошибок приложения."""


class CriteriaParseError(AppError):
    """Ошибка разбора пользовательского запроса на критерии."""


class RecipeSearchError(AppError):
    """Ошибка поиска рецептов в источнике данных."""
