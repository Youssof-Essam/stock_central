import secrets
import hashlib
from sqlalchemy.orm import Session
from app.models.APIKey import APIKey

def generate_api_key():
    raw_key = "stock_central" + secrets.token_urlsafe(32)
    prefix = raw_key[:17]
    hashed = hashlib.sha256(raw_key.encode()).hexdigest()
    return raw_key, prefix, hashed

def create_api_key(db: Session, scopes: str):
    raw, prefix, hashed = generate_api_key()

    key = APIKey(
        prefix=prefix,
        hashed_key=hashed,
        scopes=scopes,
    )

    db.add(key)
    db.commit()

    return raw

def revoke_api_key(db: Session, key_id: int):
    key = db.query(APIKey).filter(APIKey.id == key_id).first()
    if key:
        key.is_active = False
        db.commit()
    return key

