import time
from uuid import uuid4

from fastapi import Request, status
from redis import asyncio as aioredis
from starlette.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class RateLimiterMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, redis: aioredis.Redis, max_requests: int, window_seconds: int):
        super().__init__(app)
        self.redis = redis
        self.max_requests = max_requests
        self.window_seconds = window_seconds

    async def dispatch(self, request: Request, call_next):
        if request.url.path in {"/health", "/readiness", "/docs", "/openapi.json"}:
            return await call_next(request)

        ip = request.client.host if request.client else "unknown"
        key = f"rl:{ip}:{request.url.path}"
        now = time.time()
        window_start = now - self.window_seconds

        redis = self.redis or request.app.state.redis

        await redis.zremrangebyscore(key, 0, window_start)
        count = await redis.zcard(key)
        if count >= self.max_requests:
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                content={"detail": "Rate limit exceeded. Retry later."},
            )

        await redis.zadd(key, {str(uuid4()): now})
        await redis.expire(key, self.window_seconds)

        return await call_next(request)
