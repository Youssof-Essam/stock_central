from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth.admin_auth import require_admin
from app.crud.api_key import create_api_key, revoke_api_key

router = APIRouter(prefix="/admin/api-keys", tags=["admin"])

@router.post("/")
def create_key(
    scopes: str,
    db: Session = Depends(get_db),
    _ = Depends(require_admin),
):
    raw_key = create_api_key(db, scopes)
    return {"api_key": raw_key}

@router.delete("/{key_id}")
def revoke_key(
    key_id: int,
    db: Session = Depends(get_db),
    _ = Depends(require_admin),
):
    return revoke_api_key(db, key_id)

