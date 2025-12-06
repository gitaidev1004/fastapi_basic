from fastapi import APIRouter
from pydantic import BaseModel
from services.analysis.model_loader import load_model

router = APIRouter()
model = load_model("models/linear_regression_joblib.pkl") if True else None

class PredictRequest(BaseModel):
    판매수량: int
    상품가격: float
    요일: int

@router.post("/sales")
async def predict_sales(request: PredictRequest):
    X = [[request.판매수량, request.상품가격, request.요일]]
    if model is None:
        return {"predicted_sales": None}
    y_pred = model.predict(X)
    return {"predicted_sales": float(y_pred[0])}
