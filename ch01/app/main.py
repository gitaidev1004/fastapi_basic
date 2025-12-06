from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="FastAPI First Project",
    description="1.3 FastAPI 설치와 첫 API 서버 실행 실습 예제",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

class Item(BaseModel):
    name: str
    price: float

@app.post("/items/")
def create_item(item: Item):
    return {"item": item}

@app.get("/async")
async def async_endpoint():
    return {"message": "Async OK"}
