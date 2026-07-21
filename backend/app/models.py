from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, Float

class Base(DeclarativeBase):
    pass


class Sales(Base):
    __tablename__ = "sales"

    Row_ID = Column(Integer, primary_key=True)
    Order_ID = Column(String(50))
    Order_Date = Column(String(30))
    Ship_Date = Column(String(30))
    Ship_Mode = Column(String(50))
    Customer_ID = Column(String(30))
    Customer_Name = Column(String(100))
    Segment = Column(String(50))
    Country = Column(String(50))
    City = Column(String(100))
    State = Column(String(100))
    Postal_Code = Column(String(20))
    Region = Column(String(50))
    Product_ID = Column(String(50))
    Category = Column(String(50))
    Sub_Category = Column(String(50))
    Product_Name = Column(String(255))
    Sales = Column(Float)
    Quantity = Column(Integer)
    Discount = Column(Float)
    Profit = Column(Float)