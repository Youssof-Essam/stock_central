from pydantic import BaseModel
from datetime import date

class StockCreate(BaseModel):
    symbol: str
    date: date
    open: float
    high: float
    low: float
    close: float
    volume: int
    rolling_avg_20: float = None
    bb_upper: float = None
    bb_lower: float = None
