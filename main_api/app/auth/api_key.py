import hashlib
from fastapi import Security, HTTPException, Depends
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.APIKey import APIKey

api_key_header = APIKeyHeader(name="API-Key",scheme_name="api_key")

def authorize_api_key(
    api_key: str = Security(api_key_header),
    db: Session = Depends(get_db),
):
    hashed = hashlib.sha256(api_key.encode()).hexdigest()

    key = (
        db.query(APIKey)
        .filter(
            APIKey.hashed_key == hashed,
            APIKey.is_active == True
        )
        .first()
    )

    if not key:
        raise HTTPException(status_code=403)

    return key

