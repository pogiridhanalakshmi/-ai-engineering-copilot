# worker/celery_app.py

from celery import Celery
from app.core.config import settings

# --------------------------------------------------
# Create Celery instance
# --------------------------------------------------
celery_app = Celery(
    "ai_engineering_copilot",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

# --------------------------------------------------
# Celery Configuration
# --------------------------------------------------
celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    result_expires=3600,  # 1 hour
    worker_prefetch_multiplier=1,
    task_acks_late=True,
)

# --------------------------------------------------
# Auto-discover tasks
# --------------------------------------------------
celery_app.autodiscover_tasks(
    ["worker.tasks"]
)

# --------------------------------------------------
# Optional: Retry Configuration
# --------------------------------------------------
celery_app.conf.task_default_retry_delay = 5  # seconds
celery_app.conf.task_max_retries = 3