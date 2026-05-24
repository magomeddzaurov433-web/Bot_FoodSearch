"""Unit of Work для транзакционной работы сервисов с БД."""

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker


class SQLAlchemyUnitOfWork:
    """Инкапсулирует жизненный цикл асинхронной сессии и транзакции."""

    def __init__(self, session_maker: async_sessionmaker[AsyncSession]) -> None:
        self._session_maker = session_maker
        self.session: AsyncSession | None = None

    async def __aenter__(self) -> "SQLAlchemyUnitOfWork":
        """Открывает сессию перед выполнением бизнес-операции."""
        self.session = self._session_maker()
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        """Фиксирует или откатывает транзакцию и закрывает сессию."""
        if self.session is None:
            return
        if exc:
            await self.session.rollback()
        else:
            await self.session.commit()
        await self.session.close()


class SQLAlchemyUnitOfWorkFactory:
    """Порождает новый Unit of Work на каждый запрос пользователя."""

    def __init__(self, session_maker: async_sessionmaker[AsyncSession]) -> None:
        self._session_maker = session_maker

    def create(self) -> SQLAlchemyUnitOfWork:
        """Возвращает новый экземпляр SQLAlchemyUnitOfWork."""
        return SQLAlchemyUnitOfWork(self._session_maker)
