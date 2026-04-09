from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True)
    name = Column(String)

    price = Column(Float)
    last_fetched_at = Column(DateTime, default=datetime.utcnow)

    priority = Column(String, default="MEDIUM")  # HIGH / MEDIUM / LOW