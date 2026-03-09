# worker/tasks/generate_architecture.py

from worker.celery_app import celery_app
from ai_core.pipeline import AIPipeline


@celery_app.task
def generate_architecture(project_path: str):
    pipeline = AIPipeline(project_path)

    pipeline.parse_project()
    pipeline.extract_dependencies()

    architecture = pipeline.generate_architecture()

    return architecture