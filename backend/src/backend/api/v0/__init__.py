from fastapi import APIRouter

from backend.api.v0 import health

router = APIRouter(prefix="/v0")

router.include_router(health.router)
