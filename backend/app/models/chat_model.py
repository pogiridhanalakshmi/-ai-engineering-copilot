# backend/app/models/chat_model.py

from datetime import datetime
from typing import List, Dict
from app.models.utils import MongoBaseModel


class ChatHistory(MongoBaseModel):
    project_id: str
    messages: List[Dict[str, str]]
    updated_at: datetime = datetime.utcnow()