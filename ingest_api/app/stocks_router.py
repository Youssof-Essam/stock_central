from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import database, models, schemas, crud
router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ingest")
def add_stock(stock_in: schemas.StockCreate, db: Session = Depends(get_db)):
    existing = crud.get_stock(db, stock_in.symbol, stock_in.date)
    if existing:
        raise HTTPException(status_code=400, detail="Stock already exists")
    return crud.create_stock(db, stock_in)
