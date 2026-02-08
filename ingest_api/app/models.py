from sqlalchemy import Column, Integer, String, Float, Date
from app.database import Base

class Stock(Base):
    __tablename__ = "stocks"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, index=True)
    date = Column(Date)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Integer)
    rolling_avg_20 = Column(Float)
    bb_upper = Column(Float)
    bb_lower = Column(Float)
