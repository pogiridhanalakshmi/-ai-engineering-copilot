# backend/app/repositories/chat_repo.py

class ChatRepository:

    def __init__(self, db):
        self.collection = db["chat_history"]

    async def get_chat_by_project(self, project_id: str):
        return await self.collection.find_one(
            {"project_id": project_id}
        )

    async def update_chat(self, project_id: str, messages: list):
        await self.collection.update_one(
            {"project_id": project_id},
            {"$set": {"messages": messages}},
            upsert=True,
        )