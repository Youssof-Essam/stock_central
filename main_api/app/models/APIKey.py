from app.database import Base
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime

class APIKey(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True)
    prefix = Column(String, index=True)
    hashed_key = Column(String, unique=True, index=True)

    scopes = Column(String)

    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)