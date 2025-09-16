from pydantic import BaseModel, EmailStr
from typing import Optional
import enum


class RoleEnum(str, enum.Enum):
    intern = "intern"
    mentor = "mentor"
    manager = "manager"



class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    role:RoleEnum = RoleEnum.intern


class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr
    role:RoleEnum

    class Config:
        from_attributes = True



class Token(BaseModel):
    access_token : str
    token_type:str = "bearer"







