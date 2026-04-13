from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings, get_settings
from app.core.security import require_auth
from app.db.session import get_db
from app.schemas.url_schema import UrlCreate, UrlResponse
from app.services.url_service import create_short_url

router = APIRouter(prefix="/urls", tags=["shorten"])


@router.post("/shorten", response_model=UrlResponse, status_code=status.HTTP_201_CREATED)
async def shorten_url(
    payload: UrlCreate,
    principal: str = Depends(require_auth),
    db: AsyncSession = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> UrlResponse:
    url_obj = await create_short_url(db=db, payload=payload, created_by=principal)
    return UrlResponse(
        id=url_obj.id,
        long_url=url_obj.long_url,
        short_code=url_obj.short_code,
        short_url=f"{settings.app_base_url.rstrip('/')}/{url_obj.short_code}",
        is_custom=url_obj.is_custom,
        created_at=url_obj.created_at,
    )
