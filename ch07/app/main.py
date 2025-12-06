from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import chat_router, api_router, admin_router
import uvicorn

app = FastAPI(title="실시간 챗봇 프로젝트 (ch08)")

templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(chat_router.router)
app.include_router(api_router.router, prefix="/api")
app.include_router(admin_router.router, prefix="/admin")

@app.get("/chat")
def chat_page(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request, "messages": []})

if __name__ == '__main__':
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
