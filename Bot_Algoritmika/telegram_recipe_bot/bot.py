"""Точка входа Telegram-бота рекомендаций блюд."""

import asyncio
import logging

from telegram.ext import ApplicationBuilder, MessageHandler, filters

from core.container import AppContainer
from core.logging_config import LoggingConfigurator
from handlers.message_handler import MessageHandlerController


class BotApplication:
    """Собирает зависимости и запускает приложение Telegram-бота."""

    def __init__(self) -> None:
        self._container = AppContainer()

    async def run(self) -> None:
        """Инициализирует БД и запускает цикл обработки Telegram-сообщений."""
        LoggingConfigurator.configure(self._container.settings.log_level)
        logger = logging.getLogger(__name__)
        logger.info("Starting recipe bot")

        await self._container.db_initializer.initialize()

        application = ApplicationBuilder().token(self._container.settings.bot_token).build()
        handler = MessageHandlerController(
            recipe_service=self._container.recipe_service,
            parser=self._container.criteria_parser,
            session_store=self._container.session_store,
        )
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handler.handle_message))

        logger.info("Bot is running")
        await application.initialize()
        await application.start()
        await application.updater.start_polling()

        try:
            await asyncio.Event().wait()
        finally:
            await application.updater.stop()
            await application.stop()
            await application.shutdown()
            await self._container.shutdown()


class Program:
    """Предоставляет единый метод запуска для соответствия требованию без свободных функций."""

    @classmethod
    def main(cls) -> None:
        """Запускает приложение в асинхронном цикле событий."""
        app = BotApplication()
        asyncio.run(app.run())


if __name__ == "__main__":
    Program.main()
