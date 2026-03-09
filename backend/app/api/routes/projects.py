# backend/app/api/routes/projects.py

from fastapi import APIRouter, Depends
from app.api.dependencies import get_db, get_current_user
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("/")
async def create_project(
    name: str,
    description: str,
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    service = ProjectService(db)
    project_id = await service.create_project(user["_id"], name, description)
    return {"project_id": project_id}


@router.get("/")
async def list_projects(
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    service = ProjectService(db)
    return await service.get_user_projects(str(user["_id"]))