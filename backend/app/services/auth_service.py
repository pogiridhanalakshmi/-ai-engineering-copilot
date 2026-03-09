# backend/app/services/auth_service.py

from datetime import datetime
from app.core.security import hash_password, verify_password, create_access_token
from app.repositories.user_repo import UserRepository


class AuthService:

    def __init__(self, db):
        self.user_repo = UserRepository(db)

    async def register_user(self, name: str, email: str, password: str):
        existing_user = await self.user_repo.get_user_by_email(email)
        if existing_user:
            raise ValueError("User already exists")

        user_data = {
            "name": name,
            "email": email,
            "password_hash": hash_password(password),
            "role": "user",
            "created_at": datetime.utcnow(),
        }

        user_id = await self.user_repo.create_user(user_data)
        return user_id

    async def login_user(self, email: str, password: str):
        user = await self.user_repo.get_user_by_email(email)
        if not user:
            raise ValueError("Invalid credentials")

        if not verify_password(password, user["password_hash"]):
            raise ValueError("Invalid credentials")

        token = create_access_token({"sub": str(user["_id"])})
        return token