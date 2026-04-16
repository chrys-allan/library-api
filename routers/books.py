from database import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from schemas.books import BookCreate, BookResponse
from models.books import Book

router = APIRouter(prefix="/books", tags=["books"])

@router.get(
    "",
    summary="List all books",
    description="Returns all books. Can be filtered by author using query parameter."
)
def book_list(author: str = None, year: int = None, title: str = None, db: Session = Depends(get_db))  -> list[BookResponse]:
    query = db.query(Book)

    if author is not None:
        query = query.filter(Book.author == author)

    if year is not None:
        query = query.filter(Book.year == year)

    if title is not None:
        query = query.filter(Book.title.like(f"%{title}%"))

    return query.all()

@router.get(
    "/{id_book}",
    summary="Search book by ID",
    description="List books by filtering from their IDs."
)
def book_id(id_book: int, db: Session = Depends(get_db)) -> BookResponse:
    filter_book_id = db.scalars(select(Book).where(Book.id == id_book)).first()

    if filter_book_id:
        return filter_book_id
    raise HTTPException(status_code=404, detail="Book not found")

@router.post(
    "",
    status_code=201,
    summary="Create one book",
    description="Creates a new book. Returns 400 if ISBN already exists."
)
def book_create(book: BookCreate, db: Session = Depends(get_db)) -> BookResponse:
    existing_book = db.scalars(select(Book).where(Book.isbn == book.isbn)).first()
    if existing_book:
        raise HTTPException(status_code=400, detail="This book's ISBN already exists")

    new_book = Book(
        title = book.title,
        author = book.author,
        year = book.year,
        isbn = book.isbn
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book

@router.put(
    "/{id_book}",
    summary="Update book's values",
    description="Search books by ID and update its values. Returns 404 if book not found."
)
def update_book_id(data: BookCreate, id_book: int, db: Session = Depends(get_db)) -> BookResponse:
    book = db.query(Book).where(Book.id == id_book).first()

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
    description="Search books by ID and delete it from the book list." \
    "Returns 404 if book not found.",
    status_code=204
)
def delete_book(id_book: int, db: Session = Depends(get_db)) -> None:
    book = db.query(Book).where(Book.id == id_book).first()

    if book is None:
        raise HTTPException(status_code=404, detail="Book ID for delete not found.")

    db.delete(book)
    db.commit()
