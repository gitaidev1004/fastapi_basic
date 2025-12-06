# ch02_ex03_blocking.py
import asyncio, time, requests
from fastapi import FastAPI

app = FastAPI()

def blocking_io():
    time.sleep(2)
    return requests.get("https://httpbin.org/get").text

@app.get("/call_blocking")
async def call_blocking():
    result = await asyncio.to_thread(blocking_io)
    return {"length": len(result)}
