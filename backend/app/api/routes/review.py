# backend/app/api/routes/review.py

from fastapi import APIRouter, Depends
from app.api.dependencies import get_db, get_current_user
from app.services.review_service import ReviewService

router = APIRouter(prefix="/review", tags=["Review"])


@router.get("/{project_id}")
async def get_review(
    project_id: str,
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    service = ReviewService(db)
    return await service.get_project_review(project_id)