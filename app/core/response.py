from typing import Any


def success(data: Any = None) -> dict:
    """Standard success response."""
    return {
        "ok": True,
        "data": data,
        "error": None
    }


def error(message: str) -> dict:
    """Standard error response."""
    return {
        "ok": False,
        "data": None,
        "error": {
            "message": message
        }
    }