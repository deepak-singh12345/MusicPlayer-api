from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.auth import router as auth_router
from app.api.routes.songs import router as songs_router
from app.db.session import Base, engine
from app.models import song, user  # noqa: F401 — ensures tables are registered with Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Song App API", lifespan=lifespan)

app.include_router(auth_router)
app.include_router(songs_router)
