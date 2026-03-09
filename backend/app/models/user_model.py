# backend/app/models/user_model.py

from datetime import datetime
from pydantic import EmailStr
from app.models.utils import MongoBaseModel


class User(MongoBaseModel):
    name: str
    email: EmailStr
    password_hash: str
    role: str = "user"
    created_at: datetime = datetime.utcnow()