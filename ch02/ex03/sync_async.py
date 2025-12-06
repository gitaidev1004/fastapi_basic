# ch02_ex03_sync_async.py
from fastapi import FastAPI
import time, asyncio

app = FastAPI()

@app.get("/sync")
def sync_endpoint():
    time.sleep(2)  # 블로킹
    return {"msg": "done (sync)"}

@app.get("/async")
async def async_endpoint():
    await asyncio.sleep(2)  # 논블로킹
    return {"msg": "done (async)"}
