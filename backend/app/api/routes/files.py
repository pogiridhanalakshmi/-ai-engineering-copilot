# backend/app/api/routes/files.py

from fastapi import APIRouter, UploadFile, File, Depends
from app.api.dependencies import get_db, get_current_user

router = APIRouter(prefix="/files", tags=["Files"])


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    user=Depends(get_current_user),
):
    # Placeholder — implement storage logic here
    content = await file.read()

    return {
        "filename": file.filename,
        "size": len(content),
        "message": "File received"
    }