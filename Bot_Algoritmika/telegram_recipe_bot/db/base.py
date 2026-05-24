"""Базовый класс SQLAlchemy-моделей."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Единая база метаданных для всех таблиц приложения."""
