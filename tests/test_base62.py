import pytest

from app.core import base62


def test_base62_roundtrip() -> None:
    number = 123456
    assert base62.decode(base62.encode(number)) == number


def test_base62_zero() -> None:
    assert base62.encode(0) == "0"


def test_base62_invalid_character() -> None:
    with pytest.raises(ValueError):
        base62.decode("bad!")
