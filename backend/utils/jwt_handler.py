import os
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

import jwt
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
JWT_SECRET = os.getenv("JWT_SECRET", "CHANGE_THIS_SECRET")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # one week


def get_password_hash(password: str) -> str:
	return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
	return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: Dict[str, Any], expires_delta: Optional[int] = None) -> str:
	to_encode = data.copy()
	expire_minutes = expires_delta or ACCESS_TOKEN_EXPIRE_MINUTES
	expire = datetime.utcnow() + timedelta(minutes=expire_minutes)
	to_encode.update({"exp": expire})
	encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
	return encoded_jwt


def decode_access_token(token: str) -> Optional[Dict[str, Any]]:
	try:
		payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])
		return payload
	except jwt.PyJWTError:
		return None
