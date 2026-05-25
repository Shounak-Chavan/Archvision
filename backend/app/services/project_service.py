from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logging import app_logger
from app.models.project import Project


class ProjectService:
    @staticmethod
    async def get_all_projects(
        db: AsyncSession,
    ) -> list[Project]:
        try:
            result = await db.execute(
                select(Project)
            )

            projects = result.scalars().all()

            app_logger.info(
                "Fetched all projects count=%s",
                len(projects),
            )

            return projects

        except Exception as exc:
            app_logger.error(
                "Fetch projects error=%s",
                str(exc),
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to fetch projects",
            ) from exc

    @staticmethod
    async def get_project_by_slug(
        slug: str,
        db: AsyncSession,
    ) -> Project:
        try:
            result = await db.execute(
                select(Project).where(
                    Project.slug == slug
                )
            )

            project = result.scalar_one_or_none()

            if not project:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Project not found",
                )

            app_logger.info(
                "Fetched project slug=%s",
                slug,
            )

            return project

        except HTTPException:
            raise

        except Exception as exc:
            app_logger.error(
                "Fetch project error=%s",
                str(exc),
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to fetch project",
            ) from exc