from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True)
class Settings:
    bot_token: str
    cache_ttl_seconds: int = 3600
    user_rate_limit_per_minute: int = 20
    sqlite_path: str = "bot_data.db"
    enable_mock_data: bool = True
    max_query_length: int = 180
    max_photo_size_bytes: int = 8_000_000


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def load_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Не задан BOT_TOKEN в переменных окружения.")

    return Settings(
        bot_token=token,
        cache_ttl_seconds=max(60, int(os.getenv("CACHE_TTL_SECONDS", "3600"))),
        user_rate_limit_per_minute=max(1, int(os.getenv("USER_RATE_LIMIT_PER_MINUTE", "20"))),
        sqlite_path=os.getenv("SQLITE_PATH", "bot_data.db").strip() or "bot_data.db",
        enable_mock_data=_env_bool("ENABLE_MOCK_DATA", True),
        max_query_length=max(20, int(os.getenv("MAX_QUERY_LENGTH", "180"))),
        max_photo_size_bytes=max(1_000_000, int(os.getenv("MAX_PHOTO_SIZE_BYTES", "8000000"))),
    )
