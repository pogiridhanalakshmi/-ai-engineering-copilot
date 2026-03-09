# backend/app/models/file_model.py

from app.models.utils import MongoBaseModel


class FileDocument(MongoBaseModel):
    project_id: str
    file_path: str
    language: str
    size: int
    storage_path: str