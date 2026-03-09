# backend/app/repositories/project_repo.py

from bson import ObjectId


class ProjectRepository:

    def __init__(self, db):
        self.collection = db["projects"]

    async def create_project(self, project_data: dict):
        result = await self.collection.insert_one(project_data)
        return str(result.inserted_id)

    async def get_projects_by_user(self, user_id: str):
        return await self.collection.find(
            {"user_id": user_id}
        ).to_list(length=None)

    async def get_project_by_id(self, project_id: str):
        return await self.collection.find_one(
            {"_id": ObjectId(project_id)}
        )

    async def update_status(self, project_id: str, status: str):
        await self.collection.update_one(
            {"_id": ObjectId(project_id)},
            {"$set": {"status": status}},
        )

    async def delete_project(self, project_id: str):
        await self.collection.delete_one(
            {"_id": ObjectId(project_id)}
        )