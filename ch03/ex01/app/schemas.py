
from pydantic import BaseModel, Field
from typing import Optional

class ItemCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: Optional[str] = Field(None, max_length=2000)

class ItemOut(ItemCreate):
    id: int
    created_at: str
    updated_at: Optional[str] = None
