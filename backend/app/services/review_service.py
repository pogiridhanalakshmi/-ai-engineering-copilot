# backend/app/services/review_service.py

from datetime import datetime
from app.repositories.review_repo import ReviewRepository


class ReviewService:

    def __init__(self, db):
        self.review_repo = ReviewRepository(db)

    async def create_review(self, project_id: str, summary: str, issues: list):
        review_data = {
            "project_id": project_id,
            "summary": summary,
            "issues": issues,
            "generated_at": datetime.utcnow(),
        }

        return await self.review_repo.create_review(review_data)

    async def get_project_review(self, project_id: str):
        return await self.review_repo.get_review_by_project(project_id)