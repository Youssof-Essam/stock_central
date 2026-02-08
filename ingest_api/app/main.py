from fastapi import FastAPI
import app.stocks_router as stocks_router
from app.database import Base, engine
app = FastAPI(title="Stock Data API")

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created on startup!")

app.include_router(stocks_router.router, prefix="/stocks", tags=["stocks"])
