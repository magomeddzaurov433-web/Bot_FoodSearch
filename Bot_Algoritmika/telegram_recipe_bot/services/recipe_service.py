"""Сервис поиска рецептов по разобранным критериям."""

import logging

from core.errors import RecipeSearchError
from db.repositories.recipe_repository import SQLAlchemyRecipeRepository
from db.uow import SQLAlchemyUnitOfWorkFactory
from services.schemas import ParsedCriteria, RecipeDTO


class RecipeService:
    """Оркестрирует поиск рецептов через Unit of Work и репозиторий."""

    def __init__(self, uow_factory: SQLAlchemyUnitOfWorkFactory, recipe_repository: SQLAlchemyRecipeRepository) -> None:
        self._uow_factory = uow_factory
        self._recipe_repository = recipe_repository
        self._logger = logging.getLogger(__name__)

    async def find_recipes(self, criteria: ParsedCriteria) -> list[RecipeDTO]:
        """Возвращает найденные блюда или бросает доменную ошибку при сбое поиска."""
        try:
            async with self._uow_factory.create() as uow:
                if uow.session is None:
                    raise RecipeSearchError("Database session was not initialized")
                recipes = await self._recipe_repository.search_by_criteria(criteria, uow.session)
                self._logger.info("Found %s recipes for criteria=%s", len(recipes), criteria)
                return recipes
        except RecipeSearchError:
            raise
        except Exception as exc:
            self._logger.exception("Unexpected recipe search failure")
            raise RecipeSearchError("Не удалось выполнить поиск блюд") from exc
