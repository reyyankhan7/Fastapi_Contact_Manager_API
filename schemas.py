# schemas.py
from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    class Config:
        orm_mode = True

class TokenOut(BaseModel):
    token: str

class ContactCreate(BaseModel):
    name: str
    phone: str
    email: Optional[EmailStr] = None

class ContactOut(BaseModel):
    id: int
    name: str
    phone: str
    email: Optional[EmailStr] = None
    class Config:
        orm_mode = True
