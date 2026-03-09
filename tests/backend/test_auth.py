# tests/backend/test_auth.py

import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_register_and_login():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        # Register
        register_response = await ac.post(
            "/auth/register",
            params={
                "name": "Test User",
                "email": "test@example.com",
                "password": "test123"
            }
        )

        assert register_response.status_code == 200

        # Login
        login_response = await ac.post(
            "/auth/login",
            params={
                "email": "test@example.com",
                "password": "test123"
            }
        )

        assert login_response.status_code == 200
        assert "access_token" in login_response.json()