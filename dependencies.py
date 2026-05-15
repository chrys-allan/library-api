from typing import Annotated
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import SessionLocal
from models.books import Book


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DbDep = Annotated[Session, Depends(get_db)]


def get_current_book(id_book: int, db: DbDep):
    current_book = db.execute(
        select(Book).where(Book.id == id_book)
    ).scalar_one_or_none()

    if current_book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return current_book


BookDep = Annotated[Book, Depends(get_current_book)]
