from sqlalchemy import select
from app import models,schemas
async def create_post(db,post_in):
    p=models.Post(**post_in.dict())
    db.add(p); await db.commit(); await db.refresh(p); return p
async def get_post(db,id):
    r=await db.execute(select(models.Post).where(models.Post.id==id)); return r.scalars().first()
async def list_posts(db,skip=0,limit=10):
    r=await db.execute(select(models.Post).offset(skip).limit(limit)); return r.scalars().all()
async def update_post(db,id,post_in):
    p=await get_post(db,id); if not p: return None
    for k,v in post_in.dict(exclude_unset=True).items(): setattr(p,k,v)
    db.add(p); await db.commit(); await db.refresh(p); return p
async def delete_post(db,id):
    p=await get_post(db,id); if not p: return False
    await db.delete(p); await db.commit(); return True
