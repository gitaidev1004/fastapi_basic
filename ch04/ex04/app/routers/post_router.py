from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from db.database import async_session
from db.models import Post
from app.models.schemas import PostCreate, PostUpdate, PostOut

router = APIRouter()

async def get_db():
    async with async_session() as session:
        yield session

@router.post("/", response_model=PostOut)
async def create_post(payload: PostCreate, db: AsyncSession = Depends(get_db)):
    new = Post(title=payload.title, content=payload.content)
    db.add(new)
    await db.commit()
    await db.refresh(new)
    return new

@router.get("/", response_model=List[PostOut])
async def list_posts(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(Post).order_by(Post.id.desc()))
    items = q.scalars().all()
    return items

@router.get("/{post_id}", response_model=PostOut)
async def get_post(post_id: int, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(Post).where(Post.id == post_id))
    item = q.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Post not found")
    return item

@router.put("/{post_id}", response_model=PostOut)
async def update_post(post_id: int, payload: PostUpdate, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(Post).where(Post.id == post_id))
    item = q.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Post not found")
    if payload.title is not None:
        item.title = payload.title
    if payload.content is not None:
        item.content = payload.content
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item

@router.delete("/{post_id}", status_code=204)
async def delete_post(post_id: int, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(Post).where(Post.id == post_id))
    item = q.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Post not found")
    await db.delete(item)
    await db.commit()
    return None
