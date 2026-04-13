from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator


class UrlCreate(BaseModel):
    long_url: HttpUrl
    custom_slug: str | None = Field(default=None, min_length=3, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")


class UrlResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    long_url: str
    short_code: str
    short_url: str
    is_custom: bool
    created_at: datetime


class TokenRequest(BaseModel):
    api_key: str
    api_secret: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
