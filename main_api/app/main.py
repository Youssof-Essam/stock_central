from fastapi import FastAPI
from app.database import Base, engine
from app.routers import stocks, api_keys

app = FastAPI(title="Stocks API")

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created on startup!")


app.include_router(stocks.router)
app.include_router(api_keys.router)
