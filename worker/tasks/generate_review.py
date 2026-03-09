# worker/tasks/generate_review.py

from worker.celery_app import celery_app
from ai_core.pipeline import AIPipeline


@celery_app.task
def generate_review(project_path: str):
    pipeline = AIPipeline(project_path)

    pipeline.parse_project()
    pipeline.extract_dependencies()

    review = pipeline.review_project()

    return review