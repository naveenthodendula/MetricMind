from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.analytics_service import (
    get_sales_by_region,
    get_sales_by_category,
    get_monthly_sales,
    get_top_customers,
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


# -----------------------------------
# Sales by Region
# -----------------------------------
@router.get("/sales-by-region")
def sales_by_region(db: Session = Depends(get_db)):

    data = get_sales_by_region(db)

    return [
        {
            "Region": row.Region,
            "Sales": round(row.Sales, 2),
            "Profit": round(row.Profit, 2)
        }
        for row in data
    ]


# -----------------------------------
# Sales by Category
# -----------------------------------
@router.get("/sales-by-category")
def sales_by_category(db: Session = Depends(get_db)):

    data = get_sales_by_category(db)

    return [
        {
            "Category": row.Category,
            "Sales": round(row.Sales, 2)
        }
        for row in data
    ]


# -----------------------------------
# Monthly Sales Trend
# -----------------------------------
@router.get("/monthly-sales")
def monthly_sales(db: Session = Depends(get_db)):

    return get_monthly_sales(db)
# -----------------------------------
# Top Customers
# -----------------------------------
@router.get("/top-customers")
def top_customers(db: Session = Depends(get_db)):

    data = get_top_customers(db)

    return [
    {
        "Customer": row.Customer,
        "Sales": round(row.Sales, 2),
        "Profit": round(row.Profit, 2)
    }
    for row in data
]