from fastapi import FastAPI, HTTPException, Path, Query, UploadFile, File, status
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List
import asyncio
import uuid
import os

app = FastAPI(title="ch02_ex01 - FastAPI Examples")

# --- Simple root & sync/async examples ---
@app.get("/", summary="Root endpoint")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/sync", summary="Sync example")
def sync_example():
    return {"type": "sync"}

@app.get("/async", summary="Async example")
async def async_example():
    await asyncio.sleep(0.01)
    return {"type": "async"}

# --- Path, Query examples ---
@app.get("/items/{item_id}", summary="Get item with path and query params")
def get_item(
    item_id: int = Path(..., gt=0, description="Positive item id"),
    q: Optional[str] = Query(None, min_length=3, max_length=50),
    limit: int = Query(10, ge=1, le=100),
):
    return {"item_id": item_id, "q": q, "limit": limit}

@app.get("/search", summary="Search with list query params")
def search(q: Optional[str] = Query(None, min_length=3), tags: List[str] = Query([])):
    return {"q": q, "tags": tags}

# --- Pydantic models for request body ---
class Address(BaseModel):
    street: str
    city: str
    zipcode: str = Field(..., pattern=r"^\d{5}$")  # regex -> pattern

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=30)
    email: EmailStr
    addresses: Optional[List[Address]] = None

@app.post("/users", status_code=status.HTTP_201_CREATED, summary="Create user")
def create_user(user: UserCreate):
    # In a real app you'd persist the user; here we echo back
    return {"message": "created", "user": user}

# --- CRUD for items (POST, PUT, PATCH, DELETE) ---
class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

items_db = {}

@app.post("/items", status_code=status.HTTP_201_CREATED, summary="Create item")
def create_item(item: Item):
    item_id = str(uuid.uuid4())
    items_db[item_id] = item.dict()
    return {"item_id": item_id, "item": items_db[item_id]}

@app.put("/items/{item_id}", summary="Replace item")
def replace_item(item_id: str, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id] = item.dict()
    return {"item_id": item_id, "item": items_db[item_id]}

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    in_stock: Optional[bool] = None

@app.patch("/items/{item_id}", summary="Update item (partial)")
def update_item(item_id: str, item: ItemUpdate):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    stored = items_db[item_id]
    updated = item.dict(exclude_unset=True)
    stored.update(updated)
    items_db[item_id] = stored
    return {"item_id": item_id, "item": items_db[item_id]}

@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete item")
def delete_item(item_id: str):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return None

# --- File upload / download (async) ---
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/uploadfile", summary="Upload a file (async)")
async def upload_file(file: UploadFile = File(...)):
    file_location = os.path.join(UPLOAD_DIR, file.filename)
    # read in chunks asynchronously
    contents = await file.read()
    with open(file_location, "wb") as f:
        f.write(contents)
    return {"filename": file.filename, "size": len(contents)}

@app.get("/download/{filename}", summary="Download saved file")
def download_file(filename: str):
    file_location = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_location):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(path=file_location, filename=filename, media_type="application/octet-stream")

# --- Example async operation using await ---
@app.get("/background-simulate", summary="Simulate async work")
async def background_simulate(seconds: int = 1):
    await asyncio.sleep(seconds)
    return {"slept": seconds}

# --- Simple custom JSON response & status example ---
@app.get("/custom-response", summary="Custom JSONResponse and status")
def custom_response(success: bool = True):
    if success:
        return JSONResponse(status_code=200, content={"ok": True, "message": "Success"})
    else:
        return JSONResponse(status_code=400, content={"ok": False, "message": "Bad request"})
