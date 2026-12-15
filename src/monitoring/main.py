import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from monitoring.config import settings
from monitoring.logging_config import configure_logging

configure_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s", settings.app_name)
    logger.info("Environment: %s", settings.environment)

    yield

    logger.info("Shutting down %s", settings.app_name)


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A lightweight Linux host monitoring dashboard.",
    debug=settings.debug,
    lifespan=lifespan,
)


@app.get("/health")
async def health_check():
    logger.debug("Health check requested")
    return {"status": "ok"}
