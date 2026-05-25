from fastapi import (
    APIRouter,
    Depends,
    Request,
    status,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.rate_limit import limiter
from app.deps.auth import get_current_admin
from app.db.session import get_db
from app.models.user import User
from app.schemas.lead import (
    LeadCreate,
    LeadResponse,
)
from app.services.lead_service import (
    LeadService,
)

router = APIRouter(
    prefix="/leads",
    tags=["leads"],
)


@router.post(
    "/",
    response_model=LeadResponse,
    status_code=status.HTTP_201_CREATED,
)
@limiter.limit("5/minute")
async def create_lead(
    request: Request,
    payload: LeadCreate,
    db: AsyncSession = Depends(get_db),
):
    return await LeadService.create_lead(
        db,
        payload,
    )


@router.get(
    "/",
    response_model=list[LeadResponse],
)
async def get_all_leads(
    db: AsyncSession = Depends(get_db),
    current_admin: User = Depends(
        get_current_admin
    ),
):
    return await LeadService.get_all_leads(
        db
    )


@router.patch(
    "/{lead_id}/contacted",
    response_model=LeadResponse,
)
async def mark_contacted(
    lead_id: int,
    db: AsyncSession = Depends(get_db),
    current_admin: User = Depends(
        get_current_admin
    ),
):
    return await LeadService.mark_lead_contacted(
        lead_id,
        db,
    )