from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models import Sales


def get_total_sales(db: Session):
    return db.query(func.sum(Sales.Sales)).scalar()


def get_total_profit(db: Session):
    return db.query(func.sum(Sales.Profit)).scalar()


def get_total_orders(db: Session):
    return db.query(func.count(Sales.Order_ID)).scalar()


def get_average_sales(db: Session):
    return db.query(func.avg(Sales.Sales)).scalar()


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