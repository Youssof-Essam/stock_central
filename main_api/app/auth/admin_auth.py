from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader
from app.core.config import ADMIN_KEY

admin_key_header = APIKeyHeader(name="Admin-Key",scheme_name="Token")
def require_admin(api_key: str = Security(admin_key_header)):
    if api_key != ADMIN_KEY:
        raise HTTPException(status_code=403, detail=F"Key is:{ADMIN_KEY}")
    return True
