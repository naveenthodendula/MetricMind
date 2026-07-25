from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models import Sales


# -----------------------------------
# KPI Metrics
# -----------------------------------

def get_total_sales(db: Session):
    return db.query(func.sum(Sales.Sales)).scalar()


def get_total_profit(db: Session):
    return db.query(func.sum(Sales.Profit)).scalar()


def get_total_orders(db: Session):
    return db.query(func.count(Sales.Order_ID)).scalar()


def get_average_sales(db: Session):
    return db.query(func.avg(Sales.Sales)).scalar()


# -----------------------------------
# Sales by Region
# -----------------------------------

def get_sales_by_region(db: Session):

    data = (
        db.query(
            Sales.Region,
            func.sum(Sales.Sales).label("Sales"),
            func.sum(Sales.Profit).label("Profit")
        )
        .group_by(Sales.Region)
        .all()
    )

    return data


# -----------------------------------
# Sales by Category
# -----------------------------------

def get_sales_by_category(db: Session):

    data = (
        db.query(
            Sales.Category,
            func.sum(Sales.Sales).label("Sales")
        )
        .group_by(Sales.Category)
        .all()
    )

    return data


# -----------------------------------
# Monthly Sales Trend
# -----------------------------------

def get_monthly_sales(db: Session):

    month_expr = func.month(
        func.str_to_date(
            Sales.Order_Date,
            "%d-%m-%Y"
        )
    )

    data = (
        db.query(
            month_expr.label("Month"),
            func.sum(Sales.Sales).label("Sales")
        )
        .filter(month_expr != None)
        .group_by(month_expr)
        .order_by(month_expr)
        .all()
    )

    months = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    return [
        {
            "Month": months[row.Month - 1],
            "Sales": round(row.Sales, 2)
        }
        for row in data
    ]
# -----------------------------------
# Top Customers
# -----------------------------------
def get_top_customers(db: Session):

    data = (
        db.query(
            Sales.Customer_Name.label("Customer"),
            func.sum(Sales.Sales).label("Sales"),
            func.sum(Sales.Profit).label("Profit")
        )
        .group_by(Sales.Customer_Name)
        .order_by(func.sum(Sales.Sales).desc())
        .limit(10)
        .all()
    )

    return data
def get_top_customer(db: Session):

    return (
        db.query(
            Sales.Customer_Name,
            func.sum(Sales.Sales).label("Sales")
        )
        .group_by(Sales.Customer_Name)
        .order_by(func.sum(Sales.Sales).desc())
        .first()
    )
def get_best_region(db: Session):

    return (
        db.query(
            Sales.Region,
            func.sum(Sales.Sales).label("Sales")
        )
        .group_by(Sales.Region)
        .order_by(func.sum(Sales.Sales).desc())
        .first()
    )
def get_best_category(db: Session):

    return (
        db.query(
            Sales.Category,
            func.sum(Sales.Sales).label("Sales")
        )
        .group_by(Sales.Category)
        .order_by(func.sum(Sales.Sales).desc())
        .first()
    )
def get_best_month(db: Session):

    month_expr = func.month(
        func.str_to_date(
            Sales.Order_Date,
            "%d-%m-%Y"
        )
    )

    return (
        db.query(
            month_expr.label("Month"),
            func.sum(Sales.Sales).label("Sales")
        )
        .filter(month_expr != None)
        .group_by(month_expr)
        .order_by(func.sum(Sales.Sales).desc())
        .first()
    )