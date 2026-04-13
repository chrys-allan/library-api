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
def book_list(author: str = None, db: Session = Depends(get_db))  -> list[BookResponse]:

    if author is None:
        return db.query(Book).all()

    return db.query(Book).filter(Book.author == author).all()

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
def update_book_id(book: BookCreate, id_book: int) -> BookResponse:
    for current_book in book_list():
        if current_book["id"] == id_book:
            current_book["title"] = book.title
            current_book["author"] = book.author
            current_book["year"] = book.year
            current_book["isbn"] = book.isbn
            return current_book
    raise HTTPException(status_code=404, detail="Book not found")

@router.delete(
    "/{id_book}",
    summary="Delete one book",
    description="Search books by ID and delete it from the book list." \
    "Returns 404 if book not found."
)
def delete_book(id_book: int) -> None:
    book_list_copy = book_list()
    result = book_list_copy.copy()
    for book in book_list():
        if id_book == book["id"]:
            result.remove(book)
    if len(result) == len(book_list_copy):
        raise HTTPException(status_code=404, detail="Book not found")
    return {"detail": "Book removed successfully"}
