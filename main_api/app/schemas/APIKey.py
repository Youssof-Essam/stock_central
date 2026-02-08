from pydantic import BaseModel
from datetime import datetime

class APIKeyCreate(BaseModel):
    scopes: str  # "read" or "read,write"

class APIKeyRead(BaseModel):
    id: int
    prefix: str
    scopes: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True