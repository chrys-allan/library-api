from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from models.books import Book
from schemas.books import BookCreate


# List books with filters
def list_all(
    db: Session,
    author: str | None = None,
    year: int | None = None,
    title: str | None = None,
) -> list[Book]:
    stmt = select(Book)

    if author is not None:
        stmt = stmt.where(Book.author == author)

    if year is not None:
        stmt = stmt.where(Book.year == year)

    if title is not None:
        stmt = stmt.where(Book.title.like(f"%{title}%"))

    return list(db.execute(stmt).scalars().all())


# Create a new book (validates ISBN uniqueness first)
def create_book(db: Session, data: BookCreate) -> Book:
    existing_book = db.execute(
        select(Book).where(Book.isbn == data.isbn)
    ).scalar_one_or_none()

    if existing_book:
        raise HTTPException(status_code=400, detail="ISBN already exists")

    book = Book(**data.model_dump())

    db.add(book)
    db.commit()
    db.refresh(book)

    return book


# Update Book
def update_book(db: Session, book: Book, data: BookCreate) -> Book:
    book.author = data.author
    book.title = data.title
    book.year = data.year
    book.isbn = data.isbn

    db.commit()
    db.refresh(book)

    return book


# Delete book
def delete_book(
    db: Session,
    book: Book,
) -> None:
    db.delete(book)
    db.commit()
