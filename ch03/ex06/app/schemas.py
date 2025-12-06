from pydantic import BaseModel,Field
from typing import Optional
from datetime import datetime
class PostCreate(BaseModel):
    title:str=Field(...)
    content:Optional[str]=None
    author:Optional[str]=None
class PostUpdate(BaseModel):
    title:Optional[str]=None
    content:Optional[str]=None
class PostOut(BaseModel):
    id:int; title:str; content:Optional[str]; author:Optional[str]; created_at:datetime; updated_at:Optional[datetime]=None
    class Config: orm_mode=True
