from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logging import app_logger
from app.core.security import (
    create_access_token,
    verify_password,
)
from app.models.user import User
from app.schemas.auth import (
    AdminLoginRequest,
    TokenResponse,
)


class AuthService:
    @staticmethod
    async def admin_login(
        db: AsyncSession,
        payload: AdminLoginRequest,
    ) -> TokenResponse:
        try:
            result = await db.execute(
                select(User).where(
                    User.email == payload.email
                )
            )

            user = result.scalar_one_or_none()

            if (
                not user
                or not user.is_admin
                or not verify_password(
                    payload.password,
                    user.hashed_password,
                )
            ):
                app_logger.warning(
                    "Admin login failed email=%s",
                    payload.email,
                )

                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid credentials",
                )

            token = create_access_token(
                {"sub": user.email}
            )

            app_logger.info(
                "Admin login success email=%s",
                user.email,
            )

            return TokenResponse(
                access_token=token
            )

        except HTTPException:
            raise

        except Exception as exc:
            await db.rollback()

            app_logger.error(
                "Admin login error=%s",
                str(exc),
            )

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error",
            ) from exc