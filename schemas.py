from typing import Optional
from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    isbn: str
    description: Optional[str] = None

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    year: int
    isbn: str

class UserCreate(BaseModel):
    name: str
    email: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str = "member" #default
