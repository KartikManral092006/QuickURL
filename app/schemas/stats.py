from datetime import datetime

from pydantic import BaseModel


class StatsResponse(BaseModel):
    short_code: str
    long_url: str
    total_clicks: int
    last_click_at: datetime | None = None


class AnalyticsEvent(BaseModel):
    url_id: int
    ip_address: str | None
    browser: str | None
    user_agent: str | None
