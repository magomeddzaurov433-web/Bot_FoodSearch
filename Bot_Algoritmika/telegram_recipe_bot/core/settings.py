"""Модуль конфигурации приложения."""

from dataclasses import dataclass
import os


@dataclass(slots=True)
class Settings:
    """Хранит все настройки окружения в одном объекте."""

    bot_token: str
    db_host: str
    db_port: int
    db_name: str
    db_user: str
    db_password: str
    redis_host: str
    redis_port: int
    redis_db: int
    log_level: str

    @property
    def sqlalchemy_database_uri(self) -> str:
        """Возвращает DSN для асинхронного драйвера PostgreSQL."""
        return (
            f"postgresql+asyncpg://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    @property
    def redis_url(self) -> str:
        """Возвращает строку подключения к Redis."""
        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"


class SettingsFactory:
    """Создаёт объект Settings из переменных окружения."""

    @classmethod
    def create(cls) -> Settings:
        """Считывает окружение и валидирует критичные значения."""
        token = os.getenv("BOT_TOKEN", "")
        if not token:
            raise ValueError("Environment variable BOT_TOKEN is required")

        return Settings(
            bot_token=token,
            db_host=os.getenv("DB_HOST", "db"),
            db_port=int(os.getenv("DB_PORT", "5432")),
            db_name=os.getenv("DB_NAME", "recipes"),
            db_user=os.getenv("DB_USER", "postgres"),
            db_password=os.getenv("DB_PASSWORD", "postgres"),
            redis_host=os.getenv("REDIS_HOST", "redis"),
            redis_port=int(os.getenv("REDIS_PORT", "6379")),
            redis_db=int(os.getenv("REDIS_DB", "0")),
            log_level=os.getenv("LOG_LEVEL", "INFO"),
        )
