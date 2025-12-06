from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request

from routers import analysis, forecast, predict

app = FastAPI(title="Sales Analysis Service - Chapter 6")

app.include_router(analysis.router, prefix="/api/analysis", tags=["analysis"])
app.include_router(forecast.router, prefix="/api/forecast", tags=["forecast"])
app.include_router(predict.router, prefix="/api/predict", tags=["predict"])

templates = Jinja2Templates(directory="templates")

app.mount('/static', StaticFiles(directory='static'), name='static')

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("analysis/analysis_list.html", {"request": request})
