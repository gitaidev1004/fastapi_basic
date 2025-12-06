from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Jinja2 Template Example")

# 정적 파일 연결
app.mount("/static", StaticFiles(directory="static"), name="static")

# 템플릿 디렉터리 지정
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    posts = [
        {"id": 1, "title": "FastAPI 시작하기", "author": "관리자"},
        {"id": 2, "title": "Jinja2 템플릿 엔진 이해", "author": "홍길동"},
        {"id": 3, "title": "StaticFiles와 CSS 연동", "author": "이몽룡"},
    ]
    return templates.TemplateResponse("posts.html", {"request": request, "posts": posts})
