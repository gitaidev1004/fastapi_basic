# ch02_ex03_db.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select
from fastapi import FastAPI, Depends

DATABASE_URL = "postgresql+asyncpg://user:pass@localhost/dbname"

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

# 가상의 ORM 모델 예시
class User:
    id: int
    username: str

app = FastAPI()

@app.get("/users_async")
async def read_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).limit(10))
    users = result.scalars().all()
    return users
