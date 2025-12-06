# ch02_ex03_httpx.py
from fastapi import FastAPI
import httpx

app = FastAPI()

@app.get("/fetch")
async def fetch():
    async with httpx.AsyncClient(timeout=5.0) as client:
        resp = await client.get("https://httpbin.org/get")
        data = resp.json()
    return {"origin": data.get("origin")}
