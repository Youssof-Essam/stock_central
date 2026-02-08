from pydantic import BaseModel
from datetime import date

class Stock(BaseModel):
    symbol: str
    date: date
    open: float
    high: float
    low: float
    close: float
    volume: int
    rolling_avg_20: float
    bb_upper: float
    bb_lower: float