# tests/backend/test_projects.py

import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_create_project():

    async with AsyncClient(app=app, base_url="http://test") as ac:

        # Register + login first
        await ac.post(
            "/auth/register",
            params={
                "name": "Project User",
                "email": "project@example.com",
                "password": "test123"
            }
        )

        login = await ac.post(
            "/auth/login",
            params={
                "email": "project@example.com",
                "password": "test123"
            }
        )

        token = login.json()["access_token"]

        headers = {"Authorization": f"Bearer {token}"}

        response = await ac.post(
            "/projects/",
            params={
                "name": "My Project",
                "description": "Test project"
            },
            headers=headers
        )

        assert response.status_code == 200
        assert "project_id" in response.json()