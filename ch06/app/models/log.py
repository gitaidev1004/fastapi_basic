from sqlalchemy import Column, Integer, String, DateTime, Float
from app.database import Base
import datetime

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    product_id = Column(Integer, index=True)
    action_type = Column(String, index=True)  # view, like, cart, purchase
    quantity = Column(Integer, default=0)
    price = Column(Float, default=0.0)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
