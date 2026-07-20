import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
import redis.asyncio as aioredis

from .routers import router as secrets_router
from .dependencies import get_redis

@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_host = os.getenv("REDIS_HOST", "localhost")
    redis_port = int(os.getenv("REDIS_PORT", 6379))

    app.state.redis = aioredis.Redis(
        host=redis_host, 
        port=redis_port, 
        decode_responses=False, 
        max_connections=10
    )

    yield

    await app.state.redis.aclose()

app = FastAPI(lifespan=lifespan)
app.include_router(secrets_router)