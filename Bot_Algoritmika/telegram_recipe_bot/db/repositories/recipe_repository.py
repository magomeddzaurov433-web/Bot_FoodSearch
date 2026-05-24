"""Реализация репозитория рецептов на SQLAlchemy."""

from sqlalchemy import Select, or_, select

from db.models.recipe import Recipe
from services.schemas import ParsedCriteria, RecipeDTO


class SQLAlchemyRecipeRepository:
    """Строит SQL-запросы поиска блюд по нескольким тегам."""

    async def search_by_criteria(self, criteria: ParsedCriteria, session) -> list[RecipeDTO]:
        """Ищет блюда по названию/кухне/вкусам/ингредиентам с OR-логикой."""
        statement: Select[tuple[Recipe]] = select(Recipe)
        conditions = []

        if criteria.search_text:
            conditions.append(Recipe.name.ilike(f"%{criteria.search_text}%"))
        if criteria.cuisine:
            conditions.append(Recipe.cuisine.ilike(f"%{criteria.cuisine}%"))
        if criteria.tastes:
            conditions.extend([Recipe.tastes.ilike(f"%{taste}%") for taste in criteria.tastes])
        if criteria.ingredients:
            conditions.extend([Recipe.ingredients.ilike(f"%{ingredient}%") for ingredient in criteria.ingredients])

        if conditions:
            statement = statement.where(or_(*conditions))

        result = await session.execute(statement.limit(10))
        recipes = result.scalars().all()
        return [
            RecipeDTO(
                id=recipe.id,
                name=recipe.name,
                cuisine=recipe.cuisine,
                tastes=recipe.tastes,
                ingredients=recipe.ingredients,
            )
            for recipe in recipes
        ]
