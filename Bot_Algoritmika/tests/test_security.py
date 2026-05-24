from bot.security import is_safe_link, sanitize_query


def test_sanitize_query_removes_control_chars_and_limits_length() -> None:
    raw = "  test\x00\x1f product   with  spaces  "
    sanitized = sanitize_query(raw, max_length=12)
    assert sanitized == "test product"


def test_is_safe_link_accepts_https_only() -> None:
    assert is_safe_link("https://example.com/item")
    assert not is_safe_link("http://example.com/item")
    assert not is_safe_link("javascript:alert(1)")
