from __future__ import annotations

import io

from PIL import Image

try:
    import pytesseract
except ImportError:  # pragma: no cover - optional dependency
    pytesseract = None


async def extract_query_from_photo_bytes(photo_bytes: bytes) -> str:
    if not photo_bytes:
        return "товар с фото"

    if pytesseract is None:
        return "товар с фото"

    try:
        image = Image.open(io.BytesIO(photo_bytes)).convert("RGB")
        text = pytesseract.image_to_string(image, lang="rus+eng").strip()
        if not text:
            return "товар с фото"
        return " ".join(text.split())[:120]
    except Exception:
        return "товар с фото"
