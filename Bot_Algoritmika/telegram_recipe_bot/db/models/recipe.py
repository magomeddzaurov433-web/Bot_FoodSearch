"""SQLAlchemy-модель блюда."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class Recipe(Base):
    """Представляет блюдо и его теги для поиска."""

    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    cuisine: Mapped[str] = mapped_column(String(100), index=True)
    tastes: Mapped[str] = mapped_column(String(255), index=True)
    ingredients: Mapped[str] = mapped_column(String(500), index=True)
