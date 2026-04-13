from fastapi import APIRouter, Depends, HTTPException, status

from app.core.config import Settings, get_settings
from app.core.security import create_access_token
from app.schemas.url_schema import TokenRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/token", response_model=TokenResponse)
async def issue_token(payload: TokenRequest, settings: Settings = Depends(get_settings)) -> TokenResponse:
    if payload.api_key != settings.api_client_key or payload.api_secret != settings.api_client_secret:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(subject=payload.api_key, settings=settings)
    return TokenResponse(access_token=token, expires_in=settings.jwt_expire_minutes * 60)
