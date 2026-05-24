from bot.rate_limit import UserRateLimiter


def test_rate_limit_blocks_after_threshold() -> None:
    limiter = UserRateLimiter(max_requests_per_minute=2)
    user_id = 100
    assert limiter.allow(user_id)
    assert limiter.allow(user_id)
    assert not limiter.allow(user_id)
