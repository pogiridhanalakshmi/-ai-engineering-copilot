# backend/app/repositories/user_repo.py

from bson import ObjectId
from app.models.user_model import User


class UserRepository:

    def __init__(self, db):
        self.collection = db["users"]

    async def create_user(self, user_data: dict):
        result = await self.collection.insert_one(user_data)
        return str(result.inserted_id)

    async def get_user_by_email(self, email: str):
        return await self.collection.find_one({"email": email})

    async def get_user_by_id(self, user_id: str):
        return await self.collection.find_one({"_id": ObjectId(user_id)})