from fastapi import APIRouter
from services.analysis.prophet_model import get_forecast_df

router = APIRouter()

@router.get("/sales")
async def get_forecast():
    df = get_forecast_df(periods=30)
    records = df[['ds','yhat']].tail(30).to_dict(orient='records')
    return {"forecast": records}
