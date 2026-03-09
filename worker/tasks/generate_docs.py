# worker/tasks/generate_docs.py

from worker.celery_app import celery_app
from ai_core.pipeline import AIPipeline


@celery_app.task
def generate_docs(project_path: str):
    pipeline = AIPipeline(project_path)

    pipeline.parse_project()
    pipeline.extract_dependencies()

    docs = pipeline.generate_documentation()

    return docs