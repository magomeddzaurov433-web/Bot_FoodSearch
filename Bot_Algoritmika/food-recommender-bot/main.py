import asyncio
import logging

from src.bot import KeyboardFactory, MessageHandler, TelegramBot
from src.config import Settings
from src.criteria import CriterionParser
from src.repository import DishRepository
from src.services import CriterionMatcher, DishSearchService, FuzzySearch


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    )
    settings = Settings()
    repository = DishRepository(data_path=settings.data_file)
    criterion_parser = CriterionParser()
    criterion_matcher = CriterionMatcher()
    fuzzy_search = FuzzySearch()
    search_service = DishSearchService(
        dish_repository=repository,
        criterion_matcher=criterion_matcher,
        fuzzy_search=fuzzy_search,
        criterion_parser=criterion_parser,
    )
    keyboard_factory = KeyboardFactory()
    message_handler = MessageHandler(
        dish_search_service=search_service,
        keyboard_factory=keyboard_factory,
    )
    telegram_bot = TelegramBot(token=settings.telegram_token, message_handler=message_handler)
    asyncio.run(telegram_bot.run())
