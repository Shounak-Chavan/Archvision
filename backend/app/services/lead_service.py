from fastapi import (
    HTTPException,
    status,
)
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logging import app_logger
from app.models.lead import Lead
from app.schemas.lead import (
    LeadCreate,
)


class LeadService:
    @staticmethod
    async def create_lead(
        db: AsyncSession,
        payload: LeadCreate,
    ) -> Lead:
        if payload.website:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid submission",
            )

        try:
            existing_lead_result = await db.execute(
                select(Lead).where(
                    (
                        Lead.email == payload.email
                    )
                    | (
                        Lead.phone == payload.phone
                    ),
                    Lead.contacted == False,
                )
            )

            existing_lead = (
                existing_lead_result.scalar_one_or_none()
            )

            if existing_lead:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=(
                        "You already submitted an inquiry. "
                        "Please wait until we contact you."
                    ),
                )

            new_lead = Lead(
                name=payload.name,
                email=payload.email,
                phone=payload.phone,
                project_type=payload.project_type,
                message=payload.message,
            )

            db.add(new_lead)

            await db.commit()

            await db.refresh(new_lead)

            app_logger.info(
                "Lead created email=%s",
                payload.email,
            )

            return new_lead

        except HTTPException:
            await db.rollback()
            raise

        except Exception as exc:
            await db.rollback()

            app_logger.error(
                "Lead creation failed email=%s error=%s",
                payload.email,
                str(exc),
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error",
            ) from exc

    @staticmethod
    async def get_all_leads(
        db: AsyncSession,
    ) -> list[Lead]:
        try:
            result = await db.execute(
                select(Lead).order_by(
                    desc(Lead.created_at)
                )
            )

            return list(
                result.scalars().all()
            )

        except Exception as exc:
            app_logger.error(
                "Fetching leads failed error=%s",
                str(exc),
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error",
            ) from exc

    @staticmethod
    async def mark_lead_contacted(
        lead_id: int,
        db: AsyncSession,
    ) -> Lead:
        try:
            result = await db.execute(
                select(Lead).where(
                    Lead.id == lead_id
                )
            )

            lead = (
                result.scalar_one_or_none()
            )

            if not lead:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Lead not found",
                )

            lead.contacted = True

            await db.commit()

            await db.refresh(lead)

            app_logger.info(
                "Lead marked contacted id=%s",
                lead.id,
            )

            return lead

        except HTTPException:
            await db.rollback()
            raise

        except Exception as exc:
            await db.rollback()

            app_logger.error(
                "Updating lead failed id=%s error=%s",
                lead_id,
                str(exc),
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error",
            ) from exc