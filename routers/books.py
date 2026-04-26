from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from dependencies import DbDep
from schemas.books import BookCreate, BookResponse
from models.books import Book

router = APIRouter(prefix="/books", tags=["books"])

@router.get(
    "",
    summary="List all books",
    description="Returns all books. Can be filtered by author using query parameter."
)
def book_list(db: DbDep, author: str | None = None, year: int | None = None, title: str | None = None) -> list[BookResponse]:
    stmt = select(Book)

    if author is not None:
        stmt = stmt.where(Book.author == author)

    if year is not None:
        stmt = stmt.where(Book.year == year)

    if title is not None:
        stmt = stmt.where(Book.title.like(f"%{title}%"))

    return db.execute(stmt).scalars().all()

@router.get(
    "/{id_book}",
    summary="Search book by ID",
    description="List books by filtering from their IDs."
)
def get_book(id_book: int, db: DbDep) -> BookResponse:
    filter_book_id = db.execute(select(Book).where(Book.id == id_book)).scalar_one_or_none()

    if filter_book_id is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return filter_book_id

@router.post(
    "",
    status_code=201,
    summary="Create one book",
    description="Creates a new book. Returns 400 if ISBN already exists."
)
def book_create(book: BookCreate, db: DbDep) -> BookResponse:
    existing_book = db.execute(
        select(Book).where(Book.isbn == book.isbn)
        ).scalar_one_or_none()

    if existing_book:
        raise HTTPException(status_code=400, detail="ISBN already exists")

    new_book = Book(**book.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book

@router.put(
    "/{id_book}",
    summary="Update book's values",
    description="Search books by ID and update its values. Returns 404 if book not found."
)
def update_book(id_book: int, data: BookCreate, db: DbDep) -> BookResponse:
    book = db.execute(select(Book).where(Book.id == id_book)).scalar_one_or_none()

    if book is None:
        raise HTTPException(status_code=404, detail="Book ID not found")

    book.author = data.author
    book.title = data.title
    book.year = data.year
    book.isbn = data.isbn

    db.commit()
    db.refresh(book)

    return book

@router.delete(
    "/{id_book}",
    summary="Delete one book",
    description="Search books by ID and delete it from the book list. " \
    "Returns 404 if book not found.",
    status_code=204
)
def delete_book(id_book: int, db: DbDep) -> None:
    book = db.execute(select(Book).where(Book.id == id_book)).scalar_one_or_none()

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found.")

    db.delete(book)
    db.commit()
