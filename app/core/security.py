from fastapi import Request, HTTPException
from app.core.config import API_KEY_ENABLED, API_KEY
from app.db.redis import connect as redis_connect


RATE_LIMIT = 100
WINDOW = 60


def verify_api_key(request: Request) -> None:
    """Validate X-API-Key header if enabled."""
    if not API_KEY_ENABLED:
        return

    key = request.headers.get("X-API-Key")
    if key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")


def rate_limit(request: Request) -> None:
    """Simple Redis rate limiter. Skip if Redis is unavailable."""
    try:
        r = redis_connect()
        ip = request.client.host if request.client else "unknown"
        key = f"rate:{ip}"

        count = r.incr(key)

        if count == 1:
            r.expire(key, WINDOW)

        if count > RATE_LIMIT:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")

    except HTTPException:
        raise
    except Exception:
        # Skip rate limiting if Redis is not working
        return