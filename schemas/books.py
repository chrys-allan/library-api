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
