# backend/app/models/project_model.py

from datetime import datetime
from typing import List
from app.models.utils import MongoBaseModel


class Project(MongoBaseModel):
    user_id: str
    name: str
    description: str | None = None
    tech_stack: List[str] = []
    status: str = "uploaded"
    created_at: datetime = datetime.utcnow()