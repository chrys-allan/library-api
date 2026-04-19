from typing import Optional
from pydantic import BaseModel, ConfigDict

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    isbn: str
    description: Optional[str] = None

class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    year: int
    isbn: str
