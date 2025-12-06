
import uvicorn
from fastapi import FastAPI
from app.routes import router as items_router

app = FastAPI(title="FastAPI Memory DB Demo")
app.include_router(items_router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
