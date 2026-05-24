"""Создание SQLAlchemy engine/session и инициализация seed-данных."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from db.models.recipe import Recipe


class DatabaseFactory:
    """Создаёт фабрику асинхронных сессий БД."""

    @classmethod
    def create_session_maker(cls, database_uri: str) -> async_sessionmaker[AsyncSession]:
        """Конфигурирует engine и возвращает async_sessionmaker."""
        engine = create_async_engine(database_uri, echo=False, pool_pre_ping=True)
        return async_sessionmaker(engine, expire_on_commit=False)


class DatabaseInitializer:
    """Гарантирует наличие стартовых рецептов в базе после миграций."""

    def __init__(self, session_maker: async_sessionmaker[AsyncSession]) -> None:
        self._session_maker = session_maker

    async def initialize(self) -> None:
        """Добавляет seed-рецепты, если таблица ещё пуста."""
        async with self._session_maker() as session:
            result = await session.execute(select(Recipe.id).limit(1))
            if result.scalar_one_or_none() is not None:
                return

            recipes = [
                Recipe(name="Омлет с помидорами", cuisine="Европейская", tastes="нежный, солоноватый", ingredients="яйцо, молоко, помидор"),
                Recipe(name="Паста Аррабиата", cuisine="Итальянская", tastes="острый, томатный", ingredients="паста, чеснок, томат, перец чили"),
                Recipe(name="Том ям", cuisine="Тайская", tastes="острый, кислый", ingredients="креветки, лайм, чили, кокосовое молоко"),
                Recipe(name="Рататуй", cuisine="Французская", tastes="овощной, мягкий", ingredients="баклажан, кабачок, помидор"),
                Recipe(name="Карри с курицей", cuisine="Индийская", tastes="пряный, острый", ingredients="курица, карри, кокосовое молоко, лук"),
            ]
            session.add_all(recipes)
            await session.commit()
