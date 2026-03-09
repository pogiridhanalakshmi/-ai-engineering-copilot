# tests/backend/test_review.py

import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_get_review():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        # Register user
        await ac.post(
            "/auth/register",
            params={
                "name": "Review User",
                "email": "review@example.com",
                "password": "test123"
            }
        )

        login = await ac.post(
            "/auth/login",
            params={
                "email": "review@example.com",
                "password": "test123"
            }
        )

        token = login.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        # Fake project id for now
        project_id = "dummy_project_id"

        response = await ac.get(
            f"/review/{project_id}",
            headers=headers
        )

        # Since review may not exist yet, expect either 200 or null
        assert response.status_code in [200, 404]