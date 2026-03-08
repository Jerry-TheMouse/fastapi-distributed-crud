import os
import redis
from redis import Redis


_client: Redis | None = None


def connect() -> Redis:
    """Connect to Redis using REDIS_URL."""
    global _client
    if _client is not None:
        return _client

    url = os.getenv("REDIS_URL")
    if not url:
        raise ValueError("REDIS_URL is missing")

    _client = redis.from_url(url, decode_responses=True)
    return _client


def ping() -> bool:
    """Return True if Redis connection works."""
    r = connect()
    return bool(r.ping())


def close() -> None:
    """Close Redis client connection pool."""
    global _client
    if _client is not None:
        _client.close()
    _client = None