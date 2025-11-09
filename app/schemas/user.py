from pydantic import BaseModel, EmailStr
from typing import Optional
from app.models.user import RoleEnum
from typing import Literal
from datetime import datetime


class UserBase(BaseModel):
    email: str
    full_name: Optional[str] = None


class User(BaseModel):
    id: int
    email: str
    full_name: Optional[str] = None
    disabled: Optional[bool] = None
    is_verified: bool
    role: RoleEnum
    created_at: datetime 

    class Config:
        orm_mode = True

class UserCreate(UserBase):
    password: str
    role: Literal["admin", "user"] = "user"


class Token(BaseModel):
    access_token: str
    token_type: str
    

class TokenData(BaseModel):
    username: Optional[str] = None


class VerificationRequest(BaseModel):
    username: str
    code: str


class UserUpdateSchema(BaseModel):
    email: Optional[EmailStr]
    full_name: Optional[str]
    role: Optional[str]
    password: Optional[str] 
