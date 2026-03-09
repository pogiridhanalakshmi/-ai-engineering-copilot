# backend/app/db/indexes.py

from pymongo import ASCENDING


async def create_indexes(database):
    # Users
    await database["users"].create_index(
        [("email", ASCENDING)],
        unique=True,
    )

    # Projects
    await database["projects"].create_index(
        [("user_id", ASCENDING)]
    )

    # Files
    await database["files"].create_index(
        [("project_id", ASCENDING)]
    )

    # Reviews
    await database["reviews"].create_index(
        [("project_id", ASCENDING)]
    )

    # Chat History
    await database["chat_history"].create_index(
        [("project_id", ASCENDING)]
    )

    # Embeddings
    await database["embeddings"].create_index(
        [("project_id", ASCENDING)]
    )

    print("⚡ Indexes created successfully")