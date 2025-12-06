from fastapi import FastAPI
from app.routers import recommend_router, admin_router
from app.services.recommendation import RecommendationService

app = FastAPI(title="Recommendation System - Chapter07")
service = RecommendationService()

@app.on_event("startup")
async def startup_event():
    # load models asynchronously or lazily
    service.load_models()
    print("Models loaded on startup (if available)")

app.include_router(recommend_router.router)
app.include_router(admin_router.router)
