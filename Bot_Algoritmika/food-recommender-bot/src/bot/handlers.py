import logging
from typing import Dict, List, Union, final

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from src.bot.keyboards import KeyboardFactory
from src.models import Dish
from src.services import DishSearchService


@final
class MessageHandler:
    """Обрабатывает команды и текстовые сообщения пользователя."""

    def __init__(self, dish_search_service: DishSearchService, keyboard_factory: KeyboardFactory) -> None:
        self.__logger = logging.getLogger(self.__class__.__name__)
        self.__dish_search_service = dish_search_service
        self.__keyboard_factory = keyboard_factory

    def register(self, router: Router) -> None:
        """Регистрирует обработчики входящих сообщений.

        Args:
            router: Экземпляр роутера aiogram.
        """
        router.message.register(self.handle_start, CommandStart())
        router.message.register(self.handle_preferences)

    async def handle_start(self, message: Message) -> None:
        """Отправляет приветствие и примеры критериев.

        Args:
            message: Входящее сообщение пользователя.
        """
        text = (
            "Привет! Я помогу выбрать блюдо.\n\n"
            "Можно писать один или несколько критериев:\n"
            "1) Поиск: омлет\n2) Вкусы: острое, горькое\n"
            "3) Кухня: итальянская\n4) Ингредиенты: яйцо, молоко, сыр"
        )
        await message.answer(text, reply_markup=self.__keyboard_factory.create_main_keyboard())

    async def handle_preferences(self, message: Message) -> None:
        """Ищет блюда по тексту пользователя и отправляет результат.

        Args:
            message: Входящее сообщение пользователя.
        """
        if not message.text:
            await message.answer("Пожалуйста, отправь текстовый запрос с критериями.")
            return
        result = self.__dish_search_service.search(message.text)
        response = self.__format_result(result)
        self.__logger.info("Ответ пользователю сформирован")
        await message.answer(response)

    def __format_result(self, result: Dict[str, Union[List[Dish], List[str]]]) -> str:
        dishes = result.get("dishes", [])
        suggestions = result.get("suggestions", [])
        if dishes:
            lines = ["Подходящие блюда:"]
            for index, dish in enumerate(dishes, start=1):
                ingredients = ", ".join(dish.ingredients)
                lines.append(f"{index}. {dish.name} ({dish.cuisine}) — ингредиенты: {ingredients}")
            return "\n".join(lines)
        if suggestions:
            return "Совпадений не найдено. Возможно, вы имели в виду: " + ", ".join(suggestions)
        return "Совпадений не найдено. Попробуйте изменить формулировку запроса."
