# backend/app/utils/file_utils.py

import os
import shutil
from pathlib import Path

BASE_STORAGE_PATH = Path("storage")


def create_project_directories(project_id: str):
    """
    Create storage structure for a project
    """
    project_path = BASE_STORAGE_PATH / "projects" / project_id

    original_path = project_path / "original"
    parsed_path = project_path / "parsed"

    original_path.mkdir(parents=True, exist_ok=True)
    parsed_path.mkdir(parents=True, exist_ok=True)

    return project_path


async def save_uploaded_file(file, project_id: str):
    """
    Save uploaded file into project/original directory
    """
    project_path = create_project_directories(project_id)
    file_path = project_path / "original" / file.filename

    content = await file.read()

    with open(file_path, "wb") as f:
        f.write(content)

    return {
        "filename": file.filename,
        "size": len(content),
        "path": str(file_path),
    }


def delete_project_storage(project_id: str):
    """
    Delete entire project storage directory
    """
    project_path = BASE_STORAGE_PATH / "projects" / project_id

    if project_path.exists():
        shutil.rmtree(project_path)


def get_project_file_path(project_id: str, filename: str):
    """
    Get full path of a stored file
    """
    return BASE_STORAGE_PATH / "projects" / project_id / "original" / filename