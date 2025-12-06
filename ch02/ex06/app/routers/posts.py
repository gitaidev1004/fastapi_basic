from fastapi import APIRouter,Depends,HTTPException
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app import crud,schemas
from app.db import get_db
router=APIRouter(prefix='/posts')
@router.post('/',response_model=schemas.PostOut)
async def create(post_in:schemas.PostCreate,db:AsyncSession=Depends(get_db)):
    return await crud.create_post(db,post_in)
