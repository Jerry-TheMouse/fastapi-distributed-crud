from fastapi import Request
from app.core.config import API_KEY_ENABLED, API_KEY

# simple in-memory rate limit
REQUESTS = {}

def verify_api_key(request: Request) -> None:
    """
    Check API Key if enabled.
    """
    if not API_KEY_ENABLED:
        return

    key = request.headers.get("X-API-Key")
    if key != API_KEY:
        raise Exception("Invalid API Key")


def rate_limit(request: Request) -> None:
    """
    100 requests per IP per minute (simple version).
    """
    ip = request.client.host

    count = REQUESTS.get(ip, 0)
    if count > 100:
        raise Exception("Rate limit exceeded")

    REQUESTS[ip] = count + 1