# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import setup_logging
from app.db.mongodb import connect_to_mongo, close_mongo_connection
from app.db.init_db import init_db

# Import routers
from app.api.routes import (
    auth,
    projects,
    files,
    review,
    architecture,
    chat,
)

# -------------------------------------------------
# Initialize Logging
# -------------------------------------------------
setup_logging()

# -------------------------------------------------
# Create FastAPI App
# -------------------------------------------------
app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

# -------------------------------------------------
# CORS Configuration
# -------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# Startup & Shutdown Events
# -------------------------------------------------
@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()
    await init_db()
    print(" Backend started successfully")


@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()
    print(" Backend shutdown complete")


# -------------------------------------------------
# Include Routers
# -------------------------------------------------
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(files.router)
app.include_router(review.router)
app.include_router(architecture.router)
app.include_router(chat.router)


# -------------------------------------------------
# Health Check
# -------------------------------------------------
@app.get("/")
async def root():
    return {
        "app": settings.APP_NAME,
        "status": "running",
    }