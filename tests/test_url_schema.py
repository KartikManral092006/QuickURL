import pytest
from pydantic import ValidationError

from app.schemas.url_schema import UrlCreate


def test_valid_url_create() -> None:
    payload = UrlCreate(long_url="https://example.com/path", custom_slug="abc_123")
    assert str(payload.long_url) == "https://example.com/path"


def test_invalid_slug() -> None:
    with pytest.raises(ValidationError):
        UrlCreate(long_url="https://example.com", custom_slug="no space")
