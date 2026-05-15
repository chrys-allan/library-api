from datetime import date
from pydantic import BaseModel, ConfigDict, field_validator


class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    isbn: str

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Title cannot be empty or whitespace only")
        return value

    @field_validator("year")
    @classmethod
    def validate_year(cls, value: int) -> int:
        current_year = date.today().year
        if value < 1000 or value > current_year:
            raise ValueError(f"Year must be between 1000 and {current_year}")
        return value

    @field_validator("isbn")
    @classmethod
    def validate_isbn(cls, value: str) -> str:
        value = value.strip()
        if not 10 <= len(value) <= 13:
            raise ValueError("ISBN must be between 10 and 13 characters")
        return value


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    year: int
    isbn: str
