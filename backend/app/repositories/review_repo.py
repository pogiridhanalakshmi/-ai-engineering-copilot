# backend/app/repositories/review_repo.py

from bson import ObjectId


class ReviewRepository:

    def __init__(self, db):
        self.collection = db["reviews"]

    async def create_review(self, review_data: dict):
        result = await self.collection.insert_one(review_data)
        return str(result.inserted_id)

    async def get_review_by_project(self, project_id: str):
        return await self.collection.find_one(
            {"project_id": project_id}
        )