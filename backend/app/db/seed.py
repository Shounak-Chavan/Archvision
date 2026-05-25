from sqlalchemy import select
from sqlalchemy.exc import ProgrammingError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.logging import app_logger
from app.core.security import hash_password
from app.models.user import User


async def seed_admin(
    db: AsyncSession,
) -> None:
    try:
        result = await db.execute(
            select(User).where(
                User.email == settings.ADMIN_EMAIL
            )
        )

        existing_admin = (
            result.scalar_one_or_none()
        )

        if existing_admin:
            app_logger.info(
                "Admin already exists"
            )

            return

        admin = User(
            email=settings.ADMIN_EMAIL,
            hashed_password=hash_password(
                settings.ADMIN_PASSWORD
            ),
            is_admin=True,
        )

        db.add(admin)

        await db.commit()

        app_logger.info(
            "Admin seeded successfully"
        )

    except ProgrammingError:
        app_logger.warning(
            "Tables not created yet"
        )