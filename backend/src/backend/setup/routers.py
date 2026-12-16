from fastapi import APIRouter, FastAPI

from backend.api import v0, v1


def add_routers(app: FastAPI) -> None:
    """Add routers to the FastAPI application."""

    router = APIRouter(prefix="/api")
    router.include_router(v0.router)
    router.include_router(v1.router)
    app.include_router(router)
