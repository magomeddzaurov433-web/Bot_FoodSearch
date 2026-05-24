import logging
from typing import Dict, List, Union, final

from src.criteria import (
    BaseCriterion,
    CriterionParser,
    CuisineCriterion,
    IngredientCriterion,
    SearchCriterion,
    TasteCriterion,
)
from src.models import Dish, UserPreferences
from src.repository import BaseRepository
from src.services.criterion_matcher import CriterionMatcher
from src.services.fuzzy_search import FuzzySearch


@final
class DishSearchService:
    """Оркестрирует подбор блюд по пользовательским критериям."""

    def __init__(
        self,
        dish_repository: BaseRepository[Dish],
        criterion_matcher: CriterionMatcher,
        fuzzy_search: FuzzySearch,
        criterion_parser: CriterionParser,
    ) -> None:
        self.__logger = logging.getLogger(self.__class__.__name__)
        self.__dish_repository = dish_repository
        self.__criterion_matcher = criterion_matcher
        self.__fuzzy_search = fuzzy_search
        self.__criterion_parser = criterion_parser

    def search(self, text: str) -> Dict[str, Union[List[Dish], List[str]]]:
        """Подбирает блюда по свободному тексту пользователя.

        Args:
            text: Текстовый запрос пользователя.

        Returns:
            Словарь с найденными блюдами и подсказками.
        """
        preferences = self.__criterion_parser.parse(text)
        criteria = self.__build_criteria(preferences)
        dishes = self.__dish_repository.get_all()
        matched = [dish for dish in dishes if self.__criterion_matcher.match(dish, criteria)]
        top_dishes = matched[:5]
        suggestions = self.__build_suggestions(preferences, dishes) if not top_dishes else []
        self.__logger.info("Поиск завершен. Найдено блюд: %s", len(top_dishes))
        return {"dishes": top_dishes, "suggestions": suggestions}

    def __build_criteria(self, preferences: UserPreferences) -> List[BaseCriterion]:
        criteria: List[BaseCriterion] = []
        if preferences.search_text:
            criteria.append(SearchCriterion(preferences.search_text))
        if preferences.tastes:
            criteria.append(TasteCriterion(preferences.tastes))
        if preferences.cuisine:
            criteria.append(CuisineCriterion(preferences.cuisine))
        if preferences.ingredients:
            criteria.append(IngredientCriterion(preferences.ingredients))
        return criteria

    def __build_suggestions(self, preferences: UserPreferences, dishes: List[Dish]) -> List[str]:
        query = preferences.search_text or preferences.cuisine or " ".join(preferences.ingredients)
        dish_names = [dish.name for dish in dishes]
        return self.__fuzzy_search.suggest(query=query.strip(), choices=dish_names, limit=5)
