import logging
from typing import final

from aiogram import Bot, Dispatcher, Router

from src.bot.handlers import MessageHandler


@final
class TelegramBot:
    """Инкапсулирует запуск aiogram-бота и регистрацию роутов."""

    def __init__(self, token: str, message_handler: MessageHandler) -> None:
        self.__logger = logging.getLogger(self.__class__.__name__)
        self.__bot = Bot(token=token)
        self.__dispatcher = Dispatcher()
        self.__router = Router()
        self.__message_handler = message_handler

    async def run(self) -> None:
        """Регистрирует хендлеры и запускает polling."""
        self.__register_handlers()
        self.__logger.info("Бот запускается в режиме polling")
        await self.__dispatcher.start_polling(self.__bot)

    def __register_handlers(self) -> None:
        self.__message_handler.register(self.__router)
        self.__dispatcher.include_router(self.__router)
