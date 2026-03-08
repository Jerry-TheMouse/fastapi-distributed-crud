import os
import sys
import pytest
from httpx import AsyncClient, ASGITransport

# Force pytest to use this project's root first
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from app.main import app


@pytest.mark.asyncio
async def test_health() -> None:
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert body["data"]["status"] == "ok"
    assert body["error"] is None


@pytest.mark.asyncio
async def test_create_user() -> None:
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/users",
            json={
                "name": "Test User",
                "email": "testuser@example.com"
            }
        )

    assert response.status_code in [200, 400]
    body = response.json()
    assert "ok" in body
    assert "data" in body
    assert "error" in body


@pytest.mark.asyncio
async def test_create_post() -> None:
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/posts",
            json={
                "title": "Lost ID Card",
                "description": "Found near library",
                "location_found": "Main Library"
            }
        )

    assert response.status_code in [200, 400]
    body = response.json()
    assert "ok" in body
    assert "data" in body
    assert "error" in body