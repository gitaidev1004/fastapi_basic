from fastapi import APIRouter
from fastapi.responses import JSONResponse
import pandas as pd
from services.analysis.statistics import calculate_sales_stats

router = APIRouter()

@router.post("/sales")
async def sales_statistics(payload: dict):
    # payload expected to have optional start_date,end_date,category
    stats = calculate_sales_stats("data/sales.csv")
    return JSONResponse(content=stats)
