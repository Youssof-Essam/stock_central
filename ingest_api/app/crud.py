from sqlalchemy.orm import Session
from datetime import date
from typing import List
from .models import Stock
from .schemas import StockCreate

def create_stock(db: Session, stock_in: StockCreate) -> Stock:
    db_stock = Stock(**stock_in.dict())
    db.add(db_stock)
    db.commit()
    db.refresh(db_stock)
    return db_stock

def create_stocks_bulk(db: Session, stocks: List[StockCreate]) -> List[Stock]:
    db_stocks = [Stock(**stock.dict()) for stock in stocks]
    db.bulk_save_objects(db_stocks)
    db.commit()
    return db_stocks

def get_stock(db: Session, symbol: str, date_: date):
    return db.query(Stock).filter(Stock.symbol == symbol, Stock.date == date_).first()

def get_stocks(db: Session, skip: int = 0, limit: int = 100) -> List[Stock]:
    return db.query(Stock).offset(skip).limit(limit).all()
