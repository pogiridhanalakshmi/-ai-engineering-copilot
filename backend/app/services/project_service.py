# backend/app/services/project_service.py

from datetime import datetime
from app.repositories.project_repo import ProjectRepository


class ProjectService:

    def __init__(self, db):
        self.project_repo = ProjectRepository(db)

    async def create_project(self, user_id: str, name: str, description: str):
        project_data = {
            "user_id": user_id,
            "name": name,
            "description": description,
            "tech_stack": [],
            "status": "uploaded",
            "created_at": datetime.utcnow(),
        }

        return await self.project_repo.create_project(project_data)

    async def get_user_projects(self, user_id: str):
        return await self.project_repo.get_projects_by_user(user_id)

    async def update_project_status(self, project_id: str, status: str):
        await self.project_repo.update_status(project_id, status)