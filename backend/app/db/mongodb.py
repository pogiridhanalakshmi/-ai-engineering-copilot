# backend/app/db/mongodb.py

from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

class MongoDB:
    client: AsyncIOMotorClient = None


db = MongoDB()


async def connect_to_mongo():
    db.client = AsyncIOMotorClient(settings.MONGO_URI)
    print(" Connected to MongoDB")


async def close_mongo_connection():
    db.client.close()
    print(" Disconnected from MongoDB")


def get_database():
    return db.client[settings.DATABASE_NAME]