import json
from datetime import datetime, timezone
from uuid import uuid4

from fastapi import HTTPException, status
from redis import asyncio as aioredis
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.base62 import encode
from app.core.config import get_settings
from app.models.analytic import Analytics
from app.models.url_model import Url
from app.schemas.stats import StatsResponse
from app.schemas.url_schema import UrlCreate

settings = get_settings()


async def create_short_url(
    db: AsyncSession,
    payload: UrlCreate,
    created_by: str,
) -> Url:
    custom_slug = payload.custom_slug.strip() if payload.custom_slug else None

    if custom_slug:
        existing_custom = await db.scalar(select(Url).where(Url.short_code == custom_slug))
        if existing_custom:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"custom_slug '{custom_slug}' already exists",
            )

    try:
        url_obj = Url(
            long_url=str(payload.long_url),
            short_code=f"tmp-{uuid4().hex[:12]}",
            created_by=created_by,
            is_custom=bool(custom_slug),
        )
        db.add(url_obj)
        await db.flush()

        if custom_slug:
            url_obj.short_code = custom_slug
        else:
            candidate = encode(url_obj.id)
            if await db.scalar(select(Url.id).where(Url.short_code == candidate, Url.id != url_obj.id)):
                candidate = f"{candidate}{encode(url_obj.id % 62)}"
            url_obj.short_code = candidate

        await db.flush()
        await db.commit()
        await db.refresh(url_obj)
        return url_obj
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Unable to generate unique short code") from exc


async def get_url_by_code(db: AsyncSession, code: str) -> Url | None:
    return await db.scalar(select(Url).where(Url.short_code == code, Url.is_active.is_(True)))


async def resolve_long_url(db: AsyncSession, redis: aioredis.Redis, code: str) -> Url:
    cache_key = f"url:{code}"
    cached = await redis.get(cache_key)
    if cached:
        payload = json.loads(cached)
        url_obj = Url(
            id=payload["id"],
            long_url=payload["long_url"],
            short_code=payload["short_code"],
            created_by=payload.get("created_by", ""),
            is_custom=payload.get("is_custom", False),
            is_active=True,
            created_at=datetime.fromisoformat(payload["created_at"]),
        )
        return url_obj

    url_obj = await get_url_by_code(db, code)
    if not url_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Short URL not found")

    cache_payload = {
        "id": url_obj.id,
        "long_url": url_obj.long_url,
        "short_code": url_obj.short_code,
        "created_by": url_obj.created_by,
        "is_custom": url_obj.is_custom,
        "created_at": url_obj.created_at.isoformat(),
    }
    await redis.set(cache_key, json.dumps(cache_payload), ex=settings.redis_cache_ttl_seconds)
    return url_obj


async def get_stats_by_code(db: AsyncSession, code: str, owner: str) -> StatsResponse:
    url_obj = await db.scalar(select(Url).where(Url.short_code == code, Url.created_by == owner))
    if not url_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="URL stats not found")

    total_clicks = await db.scalar(select(func.count(Analytics.id)).where(Analytics.url_id == url_obj.id))
    last_click_at = await db.scalar(select(func.max(Analytics.timestamp)).where(Analytics.url_id == url_obj.id))

    return StatsResponse(
        short_code=url_obj.short_code,
        long_url=url_obj.long_url,
        total_clicks=total_clicks or 0,
        last_click_at=last_click_at,
    )
