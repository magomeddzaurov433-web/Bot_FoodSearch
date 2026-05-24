"""Обработчик входящих сообщений Telegram."""

import logging

from telegram import Update
from telegram.ext import ContextTypes

from core.errors import AppError, CriteriaParseError
from services.criteria_parser import CriteriaParser
from services.recipe_service import RecipeService
from services.session_store import RedisSessionStore


class MessageHandlerController:
    """Принимает сообщения пользователя, вызывает сервисы и формирует ответ."""

    def __init__(
        self,
        recipe_service: RecipeService,
        parser: CriteriaParser,
        session_store: RedisSessionStore,
    ) -> None:
        self._recipe_service = recipe_service
        self._parser = parser
        self._session_store = session_store
        self._logger = logging.getLogger(__name__)

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Главный сценарий обработки: parse -> search -> reply."""
        del context
        if update.effective_message is None or update.effective_user is None:
            return

        text = update.effective_message.text or ""
        user_id = update.effective_user.id

        try:
            criteria = await self._parser.parse(text)
            if not criteria.has_any_criteria():
                raise CriteriaParseError("Критерии не распознаны")

            await self._session_store.save_last_criteria(user_id, criteria)
            recipes = await self._recipe_service.find_recipes(criteria)
            response = self._build_reply(recipes)
            await update.effective_message.reply_text(response)
        except CriteriaParseError:
            await update.effective_message.reply_text(
                "Не смог распознать критерии. Напишите, например: 'Хочу острое' или 'Есть яйцо, молоко'."
            )
        except AppError as app_error:
            self._logger.warning("Business error while handling message: %s", app_error)
            await update.effective_message.reply_text("Произошла ошибка на сервере. Попробуйте позже.")
        except Exception:
            self._logger.exception("Unhandled error in telegram handler")
            await update.effective_message.reply_text("Непредвиденная ошибка. Мы уже работаем над этим.")

    def _build_reply(self, recipes) -> str:
        """Преобразует список рецептов в человекочитаемый Telegram-текст."""
        if not recipes:
            return "Ничего не найдено. Попробуйте уточнить вкусы, кухню или ингредиенты."

        lines = ["Подходящие блюда:"]
        for recipe in recipes:
            lines.append(f"- {recipe.name} ({recipe.cuisine})")
            lines.append(f"  Вкусы: {recipe.tastes}")
            lines.append(f"  Ингредиенты: {recipe.ingredients}")
        return "\n".join(lines)
