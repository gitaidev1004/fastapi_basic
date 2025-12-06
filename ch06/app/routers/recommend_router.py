from fastapi import APIRouter, HTTPException, Request
from fastapi.templating import Jinja2Templates
from app.services.recommendation import RecommendationService
from pydantic import BaseModel
from typing import List

router = APIRouter()
service = RecommendationService()
templates = Jinja2Templates(directory="app/templates")

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    image_url: str = None

class RecommendResponse(BaseModel):
    recommendations: List[ProductResponse]

@router.get("/recommend/content", response_model=RecommendResponse)
async def recommend_content(user_id: int, top_n: int = 5):
    try:
        recs = service.recommend_content(user_id, top_n)
        return {"recommendations": recs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommend/collaborative", response_model=RecommendResponse)
async def recommend_collaborative(user_id: int, top_n: int = 5):
    try:
        recs = service.recommend_collaborative(user_id, top_n)
        return {"recommendations": recs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommend/hybrid", response_model=RecommendResponse)
async def recommend_hybrid(user_id: int, top_n: int = 5, alpha: float = 0.5):
    try:
        recs = service.recommend_hybrid(user_id, top_n, alpha)
        return {"recommendations": recs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Simple template pages
@router.get("/recommend/content-page")
async def content_page(request: Request, user_id: int = 1):
    recs = service.recommend_content(user_id, top_n=8)
    return templates.TemplateResponse("recommend/content.html", {"request": request, "recommendations": recs})
