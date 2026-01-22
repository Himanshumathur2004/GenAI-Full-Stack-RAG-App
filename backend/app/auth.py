import bcrypt
from jose import jwt
from datetime import datetime, timedelta
from app.config import JWT_SECRET, JWT_ALGO

def hash_password(pwd: str) -> str:
    # Bcrypt has a 72-byte limit, truncate if necessary
    pwd_bytes = pwd.encode('utf-8')[:72]
    hashed = bcrypt.hashpw(pwd_bytes, bcrypt.gensalt())
    return hashed.decode('utf-8')

def verify_password(pwd: str, hashed: str) -> bool:
    # Apply same truncation as hash_password for consistency
    pwd_bytes = pwd.encode('utf-8')[:72]
    hashed_bytes = hashed.encode('utf-8')
    return bcrypt.checkpw(pwd_bytes, hashed_bytes)

def create_token(data: dict):
    data["exp"] = datetime.utcnow() + timedelta(days=1)
    return jwt.encode(data, JWT_SECRET, algorithm=JWT_ALGO)
