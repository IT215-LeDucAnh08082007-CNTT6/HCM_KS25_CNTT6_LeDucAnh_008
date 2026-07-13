from sqlalchemy import Column, Integer, String, Float
from database import Base

class OrdersItem(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_name = Column(String(50))
    product_code = Column(String(20))
    total_amount = Column(Float)
    status = Column(String(50))