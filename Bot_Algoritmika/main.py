from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

from bot.config import load_settings
from bot.marketplaces import MockAmazonClient, MockOzonClient, MockWildberriesClient, POLICIES
from bot.models import SearchResult
from bot.ocr import extract_query_from_photo_bytes
from bot.rate_limit import UserRateLimiter
from bot.security import hash_query, sanitize_query
from bot.service import SearchService
from bot.storage import SearchLogRecord, SearchLogRepository


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()
settings = load_settings()
rate_limiter = UserRateLimiter(max_requests_per_minute=settings.user_rate_limit_per_minute)
search_log_repo = SearchLogRepository(db_path=settings.sqlite_path)
search_log_repo.init()

clients = []
if settings.enable_mock_data:
    clients = [MockWildberriesClient(), MockOzonClient(), MockAmazonClient()]

service = SearchService(clients=clients, cache_ttl_seconds=settings.cache_ttl_seconds)

dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message) -> None:
    policy_lines = "\n".join([f"- {item.name}: {item.legal_mode}" for item in POLICIES])
    await message.answer(
        "Отправь название товара или фото товара.\n"
        "Я сравню цены и дам прямые ссылки.\n\n"
        "Юридический режим источников:\n"
        f"{policy_lines}\n\n"
        "Команды:\n"
        "/start - помощь\n"
        "/legal - юридические ограничения"
    )


@dp.message(F.text == "/legal")
async def legal_handler(message: Message) -> None:
    lines = ["Юридические рекомендации по интеграциям:"]
    for policy in POLICIES:
        lines.append(f"- {policy.name}: {policy.legal_mode}. {policy.notes}")
    lines.append("")
    lines.append("Если API недоступен, бот выдает fallback с ручными поисковыми ссылками.")
    await message.answer("\n".join(lines), disable_web_page_preview=True)


@dp.message(F.photo)
async def photo_handler(message: Message) -> None:
    if not await _is_request_allowed(message):
        return

    try:
        photo = message.photo[-1]
        if (photo.file_size or 0) > settings.max_photo_size_bytes:
            await message.answer("Фото слишком большое. Отправь изображение поменьше.")
            return

        file = await message.bot.get_file(photo.file_id)
        file_data = await message.bot.download_file(file.file_path)
        query_from_image = await extract_query_from_photo_bytes(file_data.getvalue())

        combined_query = f"{message.caption or ''} {query_from_image}".strip()
        query = sanitize_query(combined_query, max_length=settings.max_query_length)
        if not query:
            await message.answer("Не удалось распознать товар. Добавь подпись с названием.")
            return

        ranked = await service.search_ranked(query)
        reply = service.render_response(query=query, ranked=ranked)
        await message.answer(reply, disable_web_page_preview=True)
        _save_log(message, query=query, input_kind="photo", ranked=ranked)
    except Exception:
        logger.exception("photo_handler_failed")
        await message.answer("Не удалось обработать фото. Попробуй еще раз или отправь текстовый запрос.")


@dp.message(F.text)
async def text_handler(message: Message) -> None:
    if not await _is_request_allowed(message):
        return

    query = sanitize_query(message.text or "", max_length=settings.max_query_length)
    if not query:
        await message.answer("Нужен текстовый запрос или фото товара.")
        return
    if query.startswith("/"):
        await message.answer("Команда не распознана. Используй /start или /legal.")
        return

    try:
        ranked = await service.search_ranked(query)
        reply = service.render_response(query=query, ranked=ranked)
        await message.answer(reply, disable_web_page_preview=True)
        _save_log(message, query=query, input_kind="text", ranked=ranked)
    except Exception:
        logger.exception("text_handler_failed")
        await message.answer("Сервис временно недоступен. Попробуй позже.")


async def main() -> None:
    bot = Bot(token=settings.bot_token)
    await dp.start_polling(bot)


async def _is_request_allowed(message: Message) -> bool:
    if message.from_user is None:
        return False

    allowed = rate_limiter.allow(message.from_user.id)
    if not allowed:
        await message.answer("Слишком много запросов. Подожди минуту и повтори, пожалуйста.")
    return allowed


def _save_log(message: Message, query: str, input_kind: str, ranked: SearchResult) -> None:
    user = message.from_user
    if user is None:
        return
    result_kind = "exact" if ranked.exact_matches else "possible" if ranked.possible_matches else "fallback"
    best = ranked.best_offer
    search_log_repo.save(
        SearchLogRecord(
            user_id=user.id,
            username=user.username or "",
            query_hash=hash_query(query),
            query_preview=query[:40],
            input_kind=input_kind,
            result_kind=result_kind,
            best_marketplace=best.marketplace if best else None,
            best_price=best.price if best else None,
        )
    )


if __name__ == "__main__":
    asyncio.run(main())
