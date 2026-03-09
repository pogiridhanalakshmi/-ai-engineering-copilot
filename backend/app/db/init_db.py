# backend/app/db/init_db.py

from app.db.mongodb import get_database
from app.db.indexes import create_indexes


async def init_db():
    database = get_database()

    # You can create collections explicitly if needed
    collections = [
        "users",
        "projects",
        "files",
        "reviews",
        "chat_history",
        "embeddings",
    ]

    existing_collections = await database.list_collection_names()

    for collection in collections:
        if collection not in existing_collections:
            await database.create_collection(collection)
            print(f" Created collection: {collection}")

    # Create indexes
    await create_indexes(database)

    print(" Database initialized successfully")