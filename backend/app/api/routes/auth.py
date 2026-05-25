from fastapi import (
    APIRouter,
    Depends,
    Request,
    status,
)
from app.core.config import settings
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.rate_limit import limiter
from app.db.session import get_db
from app.schemas.auth import (
    AdminLoginRequest,
    MessageResponse,
)
from app.services.auth_service import (
    AuthService,
)

router = APIRouter(tags=["auth"])


@router.post(
    "/admin/login",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
)
@limiter.limit("5/minute")
async def admin_login(
    request: Request,
    payload: AdminLoginRequest,
    db: AsyncSession = Depends(get_db),
) -> JSONResponse:
    token = await AuthService.admin_login(
        db,
        payload,
    )

    response = JSONResponse(
        content={
            "message": "Login successful"
        },
        status_code=status.HTTP_200_OK,
    )

    response.set_cookie(
    key="access_token",
    value=token.access_token,
    httponly=True,
    secure=settings.APP_ENV == "production",
    samesite=(
        "none"
        if settings.APP_ENV == "production"
        else "lax"
    ),
    max_age=60 * 60 * 2,
    path="/",
)

    return response


@router.post(
    "/admin/logout",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
)
async def admin_logout() -> JSONResponse:
    response = JSONResponse(
        content={
            "message": "Logout successful"
        },
        status_code=status.HTTP_200_OK,
    )

    response.delete_cookie("access_token")

    return response