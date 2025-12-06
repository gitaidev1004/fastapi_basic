from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from db.database import async_session
from db.models import User
from app.models.schemas import UserCreate, UserOut

router = APIRouter()

async def get_db():
    async with async_session() as session:
        yield session

@router.post("/", response_model=UserOut)
async def create_user(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(User).where(User.username == payload.username))
    exists = q.scalar_one_or_none()
    if exists:
        raise HTTPException(status_code=400, detail="username exists")
    new = User(username=payload.username, email=payload.email)
    db.add(new)
    await db.commit()
    await db.refresh(new)
    return new

@router.get("/", response_model=List[UserOut])
async def list_users(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(User))
    return q.scalars().all()
