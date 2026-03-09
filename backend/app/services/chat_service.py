# backend/app/services/chat_service.py

from app.repositories.chat_repo import ChatRepository


class ChatService:

    def __init__(self, db):
        self.chat_repo = ChatRepository(db)

    async def get_chat_history(self, project_id: str):
        chat = await self.chat_repo.get_chat_by_project(project_id)
        return chat if chat else {"messages": []}

    async def add_message(self, project_id: str, message: dict):
        chat = await self.chat_repo.get_chat_by_project(project_id)

        if not chat:
            messages = [message]
        else:
            messages = chat["messages"]
            messages.append(message)

        await self.chat_repo.update_chat(project_id, messages)

        return messages