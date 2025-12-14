from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel, EmailStr
from typing import Dict

from utils.jwt_handler import create_access_token, verify_password, get_password_hash
from database.connection import users_col


router = APIRouter()


class SignupIn(BaseModel):
	name: str
	email: EmailStr
	password: str


class LoginIn(BaseModel):
	email: EmailStr
	password: str


@router.post('/signup')
def signup(inp: SignupIn):
	existing = users_col.find_one({"email": inp.email})
	if existing:
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='User exists')

	pwd_hash = get_password_hash(inp.password)
	user_doc: Dict = {
		"name": inp.name,
		"email": inp.email,
		"passwordHash": pwd_hash,
		"createdAt": None,
		"profile": {},
	}
	users_col.insert_one(user_doc)
	token = create_access_token({"sub": inp.email})
	return {"access_token": token, "token_type": "bearer"}


@router.post('/login')
def login(inp: LoginIn):
	user = users_col.find_one({"email": inp.email})
	if not user or not verify_password(inp.password, user.get('passwordHash', '')):
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')
	token = create_access_token({"sub": inp.email})
	return {"access_token": token, "token_type": "bearer"}