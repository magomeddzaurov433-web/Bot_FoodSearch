from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(slots=True)
class UserPreferences:
    """Структура пользовательских критериев поиска."""

    search_text: Optional[str] = None
    tastes: List[str] = field(default_factory=list)
    cuisine: Optional[str] = None
    ingredients: List[str] = field(default_factory=list)
