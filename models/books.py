from typing import Optional
from database import Base
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30), unique=True)
    author: Mapped[str]
    year: Mapped[int]
    isbn: Mapped[str] = mapped_column(String(10), unique=True)
    description: Mapped[Optional[str]] = mapped_column()
