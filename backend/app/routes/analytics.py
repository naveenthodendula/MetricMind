from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Sales

router = APIRouter()


# ----------------------------
# Sales by Region
# ----------------------------
@router.get("/regions")
def sales_by_region(db: Session = Depends(get_db)):

    data = (
        db.query(
            Sales.Region,
            func.sum(Sales.Sales).label("TotalSales"),
            func.sum(Sales.Profit).label("TotalProfit")
        )
        .group_by(Sales.Region)
        .all()
    )

    return [
        {
            "Region": row.Region,
            "Sales": round(row.TotalSales,2),
            "Profit": round(row.TotalProfit,2)
        }
        for row in data
    ]


# ----------------------------
# Sales by Category
# ----------------------------
@router.get("/categories")
def sales_by_category(db: Session = Depends(get_db)):

    data = (
        db.query(
            Sales.Category,
            func.sum(Sales.Sales).label("TotalSales")
        )
        .group_by(Sales.Category)
        .all()
    )

    return [
        {
            "Category": row.Category,
            "Sales": round(row.TotalSales,2)
        }
        for row in data
    ]