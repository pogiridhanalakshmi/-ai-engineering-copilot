# backend/app/api/routes/auth.py

from fastapi import APIRouter, Depends, HTTPException
from app.api.dependencies import get_db
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
async def register(name: str, email: str, password: str, db=Depends(get_db)):
    service = AuthService(db)

    try:
        user_id = await service.register_user(name, email, password)
        return {"message": "User created", "user_id": user_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login")
async def login(email: str, password: str, db=Depends(get_db)):
    service = AuthService(db)

    try:
        token = await service.login_user(email, password)
        return {"access_token": token}
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))