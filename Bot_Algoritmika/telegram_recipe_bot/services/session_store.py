"""Хранилище пользовательских предпочтений в Redis."""

import json

from redis.asyncio import Redis

from services.schemas import ParsedCriteria


class RedisSessionStore:
    """Сохраняет последние критерии запроса пользователя для контекста диалога."""

    def __init__(self, redis: Redis, ttl_seconds: int = 3600) -> None:
        self._redis = redis
        self._ttl_seconds = ttl_seconds

    async def save_last_criteria(self, user_id: int, criteria: ParsedCriteria) -> None:
        """Сериализует критерии и сохраняет их с TTL."""
        payload = {
            "search_text": criteria.search_text,
            "tastes": criteria.tastes,
            "cuisine": criteria.cuisine,
            "ingredients": criteria.ingredients,
        }
        await self._redis.set(self._build_key(user_id), json.dumps(payload, ensure_ascii=False), ex=self._ttl_seconds)

    async def get_last_criteria(self, user_id: int) -> ParsedCriteria | None:
        """Возвращает последние сохраненные критерии пользователя, если они есть."""
        raw = await self._redis.get(self._build_key(user_id))
        if not raw:
            return None
        data = json.loads(raw)
        return ParsedCriteria(
            search_text=data.get("search_text"),
            tastes=data.get("tastes", []),
            cuisine=data.get("cuisine"),
            ingredients=data.get("ingredients", []),
        )

    def _build_key(self, user_id: int) -> str:
        """Формирует ключ Redis для конкретного пользователя."""
        return f"recipe_bot:user:{user_id}:last_criteria"
