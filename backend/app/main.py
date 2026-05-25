from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi.middleware import SlowAPIMiddleware
from sqlalchemy import text

from app.db.session import AsyncSessionLocal
from app.api.routes.api import api_router
from app.core.config import settings
from app.core.logging import (
    app_logger,
    setup_logging,
)
from app.core.rate_limit import (
    RateLimitExceeded,
    limiter,
    rate_limit_exceeded_handler,
)
from app.db.session import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()

    app_logger.info(
        "Starting application..."
    )

    await init_db()

    yield

    app_logger.info(
        "Shutting down application..."
    )


app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan,
)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    rate_limit_exceeded_handler,
)

app.add_middleware(
    SlowAPIMiddleware
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_URL
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)


@app.get("/")
async def root():
    return {
        "message": "Architecture API Running"
    }


@app.get("/health")
async def health_check():
    try:
        async with AsyncSessionLocal() as db:
            await db.execute(
                text("SELECT 1")
            )

        return {
            "status": "ok",
            "database": "connected",
        }

    except Exception:
        return {
            "status": "error",
            "database": "disconnected",
        }