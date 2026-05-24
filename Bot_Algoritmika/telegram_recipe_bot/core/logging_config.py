"""Настройка логирования приложения."""

import logging


class LoggingConfigurator:
    """Централизует формат и уровень логов для всех модулей."""

    @classmethod
    def configure(cls, log_level: str) -> None:
        """Поднимает базовую конфигурацию logging, если она ещё не настроена."""
        logging.basicConfig(
            level=getattr(logging, log_level.upper(), logging.INFO),
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        )
