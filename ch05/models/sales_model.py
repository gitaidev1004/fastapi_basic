from sqlalchemy import Column, Integer, Float, Date, String
from database import Base

class Sales(Base):
    __tablename__ = 'sales'
    id = Column(Integer, primary_key=True, index=True)
    판매일자 = Column(String, index=True)
    상품ID = Column(Integer, index=True)
    상품명 = Column(String)
    카테고리 = Column(String)
    판매수량 = Column(Integer)
    판매금액 = Column(Float)
    고객ID = Column(Integer, index=True)
