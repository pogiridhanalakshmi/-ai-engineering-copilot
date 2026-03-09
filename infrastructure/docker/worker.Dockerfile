# infrastructure/docker/worker.Dockerfile

FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./backend /app
COPY ./worker /app/worker
COPY ./ai_core /app/ai_core

CMD ["celery", "-A", "worker.celery_app", "worker", "--loglevel=info"]