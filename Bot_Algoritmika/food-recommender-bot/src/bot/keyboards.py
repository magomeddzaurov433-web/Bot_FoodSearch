from typing import final

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


@final
class KeyboardFactory:
    """Создаёт клавиатуры для сценариев бота."""

    def create_main_keyboard(self) -> ReplyKeyboardMarkup:
        """Формирует базовую клавиатуру с подсказкой для пользователя.

        Returns:
            Клавиатура с кнопкой примера запроса.
        """
        return ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(text="омлет, острое, итальянская, яйцо")]],
            resize_keyboard=True,
            one_time_keyboard=False,
        )
