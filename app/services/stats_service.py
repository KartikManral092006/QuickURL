from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.models.analytic import Analytics


def extract_browser(user_agent: str | None) -> str | None:
    if not user_agent:
        return None
    candidates = ["Chrome", "Firefox", "Safari", "Edge", "Opera", "PostmanRuntime", "curl"]
    for browser in candidates:
        if browser in user_agent:
            return browser
    return "Unknown"


async def record_analytics(
    session_factory: async_sessionmaker[AsyncSession],
    url_id: int,
    ip_address: str | None,
    user_agent: str | None,
) -> None:
    async with session_factory() as db:
        event = Analytics(
            url_id=url_id,
            ip_address=ip_address,
            user_agent=user_agent,
            browser=extract_browser(user_agent),
            timestamp=datetime.now(timezone.utc),
        )
        db.add(event)
        await db.commit()
