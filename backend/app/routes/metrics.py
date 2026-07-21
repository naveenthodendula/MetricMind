from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.analytics_service import *

router = APIRouter()


@router.get("/metrics")
def metrics(db: Session = Depends(get_db)):

    return {
        "total_sales": round(get_total_sales(db),2),
        "total_profit": round(get_total_profit(db),2),
        "total_orders": get_total_orders(db),
        "average_sales": round(get_average_sales(db),2)
    }