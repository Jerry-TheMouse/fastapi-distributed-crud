import redis
from app.core.config import REDIS_URL

client = None

def get_redis():
    global client
    if client is None:
        if not REDIS_URL:
            raise Exception("REDIS_URL not set")
        client = redis.from_url(REDIS_URL)
    return client