from fastapi import APIRouter

from app.api.routers.auth import router as auth_router
from app.api.routers.shorten import router as shorten_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth_router)
api_router.include_router(shorten_router)
