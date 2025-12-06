from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String,Text,DateTime,func
Base=declarative_base()
class Post(Base):
    __tablename__='posts'
    id=Column(Integer,primary_key=True)
    title=Column(String(255))
    content=Column(Text)
    author=Column(String(100))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),onupdate=func.now())
