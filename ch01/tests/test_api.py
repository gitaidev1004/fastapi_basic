import asyncio
import httpx
import pytest

BASE_URL = "http://127.0.0.1:8000"

@pytest.mark.asyncio
async def test_read_root():
    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        r = await client.get("/")
        assert r.status_code == 200
        assert r.json() == {"message": "Hello, FastAPI!"}

@pytest.mark.asyncio
async def test_create_item():
    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        data = {"name": "Pen", "price": 1.2}
        r = await client.post("/items/", json=data)
        assert r.status_code == 200
        assert r.json()["item"] == data
