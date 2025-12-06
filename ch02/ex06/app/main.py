from fastapi import FastAPI
from app.routers import posts
from app.db import engine
from app.models import Base
app=FastAPI()
app.include_router(posts.router)
@app.on_event('startup')
async def startup():
    async with engine.begin() as c: await c.run_sync(Base.metadata.create_all)
