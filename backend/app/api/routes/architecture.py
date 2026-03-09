# backend/app/api/routes/architecture.py

from fastapi import APIRouter, Depends
from app.api.dependencies import get_db, get_current_user
from app.services.architecture_service import ArchitectureService

router = APIRouter(prefix="/architecture", tags=["Architecture"])


@router.get("/{project_id}")
async def generate_architecture(
    project_id: str,
    db=Depends(get_db),
    user=Depends(get_current_user),
):
    service = ArchitectureService(db)
    architecture = await service.generate_architecture({"project_id": project_id})
    return architecture