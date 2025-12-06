from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base
import datetime

class RecommendationLog(Base):
    __tablename__ = "recommendation_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    product_id = Column(Integer, index=True)
    recommend_type = Column(String, index=True)  # content|collaborative|hybrid
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
