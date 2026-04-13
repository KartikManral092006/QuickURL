from fastapi import APIRouter, BackgroundTasks, Depends, Request
from fastapi.responses import RedirectResponse
from redis import asyncio as aioredis
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import require_auth
from app.db.session import AsyncSessionLocal, get_db
from app.schemas.stats import StatsResponse
from app.services.stats_service import record_analytics
from app.services.url_service import get_stats_by_code, resolve_long_url

router = APIRouter(tags=["redirect"])


@router.get("/stats/{code}", response_model=StatsResponse)
async def get_stats(
    code: str,
    principal: str = Depends(require_auth),
    db: AsyncSession = Depends(get_db),
) -> StatsResponse:
    return await get_stats_by_code(db=db, code=code, owner=principal)


@router.get("/{code}")
async def redirect_to_url(
    code: str,
    request: Request,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
) -> RedirectResponse:
    redis: aioredis.Redis = request.app.state.redis
    url_obj = await resolve_long_url(db=db, redis=redis, code=code)

    ip_address = request.client.host if request.client else None
    user_agent = request.headers.get("user-agent")
    background_tasks.add_task(record_analytics, AsyncSessionLocal, url_obj.id, ip_address, user_agent)

    return RedirectResponse(url=url_obj.long_url, status_code=302)
