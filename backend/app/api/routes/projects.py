from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.project import ProjectResponse
from app.services.project_service import (
    ProjectService,
)

router = APIRouter(
    prefix="/projects",
    tags=["projects"],
)


@router.get(
    "/",
    response_model=list[ProjectResponse],
)
async def get_projects(
    db: AsyncSession = Depends(get_db),
):
    return await ProjectService.get_all_projects(
        db
    )


@router.get(
    "/{slug}",
    response_model=ProjectResponse,
)
async def get_project(
    slug: str,
    db: AsyncSession = Depends(get_db),
):
    return await ProjectService.get_project_by_slug(
        slug,
        db,
    )