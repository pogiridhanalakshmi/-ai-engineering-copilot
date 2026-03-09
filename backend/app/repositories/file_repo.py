# backend/app/repositories/file_repo.py

from bson import ObjectId


class FileRepository:

    def __init__(self, db):
        self.collection = db["files"]

    async def create_file(self, file_data: dict):
        result = await self.collection.insert_one(file_data)
        return str(result.inserted_id)

    async def get_files_by_project(self, project_id: str):
        return await self.collection.find(
            {"project_id": project_id}
        ).to_list(length=None)

    async def delete_files_by_project(self, project_id: str):
        await self.collection.delete_many(
            {"project_id": project_id}
        )