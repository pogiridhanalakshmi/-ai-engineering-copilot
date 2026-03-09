# backend/app/models/embedding_model.py

from typing import List, Dict, Any
from app.models.utils import MongoBaseModel


class Embedding(MongoBaseModel):
    project_id: str
    file_id: str
    chunk_id: str
    embedding: List[float]
    metadata: Dict[str, Any]