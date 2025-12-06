from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.config import settings
DATABASE_URL = settings.DATABASE_URL
engine = create_async_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine,class_=AsyncSession,expire_on_commit=False)
async def get_db():
    async with SessionLocal() as s:
        yield s
