# backend/app/api/routes/chat.py

from fastapi import APIRouter, Depends
from app.api.dependencies import get_db, get_current_user
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.get("/{project_id}")
async def get_chat(
    project_id: str,
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    service = ChatService(db)
    return await service.get_chat_history(project_id)


@router.post("/{project_id}")
async def send_message(
    project_id: str,
    message: str,
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    service = ChatService(db)

    user_message = {"role": "user", "content": message}
    messages = await service.add_message(project_id, user_message)

    # Placeholder AI reply
    ai_message = {"role": "assistant", "content": "AI response coming soon"}
    messages = await service.add_message(project_id, ai_message)

    return {"reply": ai_message["content"]}