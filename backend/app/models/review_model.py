# backend/app/models/review_model.py

from datetime import datetime
from typing import List, Dict, Any
from app.models.utils import MongoBaseModel


class Review(MongoBaseModel):
    project_id: str
    summary: str
    issues: List[Dict[str, Any]]
    generated_at: datetime = datetime.utcnow()