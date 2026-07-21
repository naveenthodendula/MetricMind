from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Sales

router = APIRouter()


@router.get("/sales")
def get_sales(limit: int = 10, db: Session = Depends(get_db)):
    sales = db.query(Sales).limit(limit).all()

    result = []

    for row in sales:
        result.append({
            "Order_ID": row.Order_ID,
            "Customer": row.Customer_Name,
            "Category": row.Category,
            "Region": row.Region,
            "Sales": row.Sales,
            "Profit": row.Profit
        })

    return result