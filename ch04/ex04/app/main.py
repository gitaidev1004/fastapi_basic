from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from db.database import init_models
from app.routers import post_router, user_router

app = FastAPI(title="ch04.ex04 - Data & UI Demo")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

app.include_router(post_router.router, prefix="/api/posts", tags=["posts"])
app.include_router(user_router.router, prefix="/api/users", tags=["users"])

@app.on_event("startup")
async def startup_event():
    await init_models()

@app.get("/", include_in_schema=False)
async def index(request: Request):
    return templates.TemplateResponse("posts.html", {"request": request, "note": "서버가 준비되었습니다."})
