"""Простой DI-контейнер для сборки приложения."""

from redis.asyncio import Redis

from core.settings import SettingsFactory, Settings
from db.database import DatabaseFactory, DatabaseInitializer
from db.repositories.recipe_repository import SQLAlchemyRecipeRepository
from db.uow import SQLAlchemyUnitOfWorkFactory
from services.criteria_parser import CriteriaParser
from services.recipe_service import RecipeService
from services.session_store import RedisSessionStore


class AppContainer:
    """Собирает зависимости и предоставляет готовые сервисы верхним слоям."""

    def __init__(self) -> None:
        self.settings: Settings = SettingsFactory.create()
        self.session_maker = DatabaseFactory.create_session_maker(self.settings.sqlalchemy_database_uri)
        self.db_initializer = DatabaseInitializer(self.session_maker)
        self.uow_factory = SQLAlchemyUnitOfWorkFactory(self.session_maker)
        self.recipe_repository = SQLAlchemyRecipeRepository()
        self.criteria_parser = CriteriaParser()
        self.recipe_service = RecipeService(self.uow_factory, self.recipe_repository)
        self.redis_client = Redis.from_url(self.settings.redis_url, decode_responses=True)
        self.session_store = RedisSessionStore(self.redis_client)

    async def shutdown(self) -> None:
        """Освобождает сетевые ресурсы и закрывает соединения."""
        await self.redis_client.aclose()
