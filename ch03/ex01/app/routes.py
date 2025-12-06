
from fastapi import APIRouter, HTTPException, status
from typing import List
from app import memory_db, schemas

router = APIRouter(prefix="/items", tags=["items"])

@router.post("/", response_model=schemas.ItemOut, status_code=status.HTTP_201_CREATED)
async def create_item(item: schemas.ItemCreate):
    data = item.dict()
    rec = await memory_db.create_record(data)
    return schemas.ItemOut(**rec)

@router.get("/", response_model=List[schemas.ItemOut])
async def list_items():
    recs = await memory_db.list_records()
    return [schemas.ItemOut(**r) for r in recs]

@router.get("/{item_id}", response_model=schemas.ItemOut)
async def get_item(item_id: int):
    rec = await memory_db.read_record(item_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Item not found")
    return schemas.ItemOut(**rec)

@router.put("/{item_id}", response_model=schemas.ItemOut)
async def replace_item(item_id: int, item: schemas.ItemCreate):
    rec = await memory_db.update_record(item_id, item.dict())
    if not rec:
        raise HTTPException(status_code=404, detail="Item not found")
    return schemas.ItemOut(**rec)

@router.patch("/{item_id}", response_model=schemas.ItemOut)
async def patch_item(item_id: int, item: schemas.ItemCreate):
    rec = await memory_db.patch_record(item_id, item.dict(exclude_unset=True))
    if not rec:
        raise HTTPException(status_code=404, detail="Item not found")
    return schemas.ItemOut(**rec)

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):
    ok = await memory_db.delete_record(item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Item not found")
    return None
