import logging
import os
from typing import final

from dotenv import load_dotenv


@final
class Settings:
    """Загружает и хранит конфигурацию приложения из .env."""

    def __init__(self) -> None:
        self.__logger = logging.getLogger(self.__class__.__name__)
        load_dotenv()
        self.__telegram_token = os.getenv("TELEGRAM_BOT_TOKEN", "")
        self.__data_file = os.getenv("DISHES_DATA_FILE", "data/dishes.json")
        self.__postgres_db = os.getenv("POSTGRES_DB", "food_bot")
        self.__postgres_user = os.getenv("POSTGRES_USER", "food_user")
        self.__postgres_password = os.getenv("POSTGRES_PASSWORD", "food_password")
        self.__validate()

    @property
    def telegram_token(self) -> str:
        """Возвращает токен Telegram-бота."""
        return self.__telegram_token

    @property
    def data_file(self) -> str:
        """Возвращает путь к JSON-файлу с блюдами."""
        return self.__data_file

    @property
    def postgres_db(self) -> str:
        """Возвращает имя базы данных PostgreSQL."""
        return self.__postgres_db

    @property
    def postgres_user(self) -> str:
        """Возвращает имя пользователя PostgreSQL."""
        return self.__postgres_user

    @property
    def postgres_password(self) -> str:
        """Возвращает пароль пользователя PostgreSQL."""
        return self.__postgres_password

    def __validate(self) -> None:
        if not self.__telegram_token:
            self.__logger.warning("TELEGRAM_BOT_TOKEN не задан в окружении")
