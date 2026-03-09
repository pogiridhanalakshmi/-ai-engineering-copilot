# worker/tasks/analyze_project.py

from worker.celery_app import celery_app
from ai_core.pipeline import AIPipeline


@celery_app.task
def analyze_project(project_path: str):
    pipeline = AIPipeline(project_path)

    parse_result = pipeline.parse_project()
    dependencies = pipeline.extract_dependencies()
    rag_status = pipeline.build_rag_index()

    return {
        "parse_result": parse_result,
        "dependencies": dependencies,
        "rag_status": rag_status,
    }