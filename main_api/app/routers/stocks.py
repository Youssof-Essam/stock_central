from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from app.auth.api_key import authorize_api_key
from app.models.Stock import Stock
from app.database import get_db
from sqlalchemy.orm import Session
from datetime import date

router = APIRouter(prefix="/stocks", tags=["stocks"])

@router.get("/")
def list_stocks(
    db: Session = Depends(get_db),
    key = Depends(authorize_api_key),
    symbols: Optional[List[str]] = Query(None),
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    limit: int = Query(100, le=1000),
    offset: int = Query(0, ge=0),
):
    query = db.query(Stock)

    if symbols:
        query = query.filter(Stock.symbol.in_(symbols))

    if start_date:
        query = query.filter(Stock.date >= start_date)

    if end_date:
        query = query.filter(Stock.date <= end_date)

    return query.limit(limit).offset(offset).all()
