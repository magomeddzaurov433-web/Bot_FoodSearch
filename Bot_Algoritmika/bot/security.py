from __future__ import annotations

import hashlib
import re
from urllib.parse import urlparse


def sanitize_query(text: str, *, max_length: int) -> str:
    text = (text or "").strip()
    # Remove control characters and collapse spaces.
    text = re.sub(r"[\x00-\x1f\x7f]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:max_length]


def is_safe_link(url: str) -> bool:
    parsed = urlparse(url)
    if parsed.scheme != "https":
        return False
    return bool(parsed.netloc)


def hash_query(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
