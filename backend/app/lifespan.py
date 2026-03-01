# app/lifespan.py

from contextlib import asynccontextmanager
from fastapi import FastAPI
import asyncio

from app.core.database import engine
from app.models.base import Base
from app.workers.celery_app import celery_app
from app.core.config import settings
from app.core.logging import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    # -------------------------
    # STARTUP EVENTS
    # -------------------------
    logger.info("🚀 Starting Visiting Card Extractor API...")

    # Create DB tables (for development only)
    if settings.ENVIRONMENT == "development":
        logger.info("Creating database tables...")
        Base.metadata.create_all(bind=engine)

    # Test DB connection
    try:
        with engine.connect() as connection:
            logger.info("✅ Database connected successfully.")
    except Exception as e:
        logger.error(f"❌ Database connection failed: {e}")
        raise e

    # Initialize Celery
    try:
        celery_app.control.ping(timeout=1.0)
        logger.info("✅ Celery connected successfully.")
    except Exception:
        logger.warning("⚠️ Celery worker not running.")

    # Initialize additional async tasks if needed
    await asyncio.sleep(0.1)

    yield

    # -------------------------
    # SHUTDOWN EVENTS
    # -------------------------
    logger.info("🛑 Shutting down Visiting Card Extractor API...")

    # Proper cleanup if needed
    await asyncio.sleep(0.1)

