from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.services.elastic import init_index
from app.db.session import async_session_maker
from app.routers import api
from app.routers import web

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_session_maker() as session:
        await init_index(session)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(web.router)
app.include_router(api.router)
