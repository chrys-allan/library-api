from fastapi import APIRouter, HTTPException
from schemas.books import BookCreate, BookResponse

router = APIRouter(prefix="/books", tags=["books"])

@router.get("")
def book_list(author: str = None) -> list[BookResponse]:
    books = [
        {
            "id": 1,
            "title": "Little Prince",
            "author": "Antoine de Saint-Exupéry",
            "year": "2010",
            "isbn": "1293"
        },

        {
            "id": 2,
            "title": "Percy Jackson (The Lightning Thief)",
            "author": "Rick Riordan",
            "year": "2011",
            "isbn": "08120398123"
        },

        {
            "id": 3,
            "title": "Harry Potter - Goblet of Fire",
            "author": "J.K. Rowling",
            "year": "1998",
            "isbn": "01983232"
        }
    ]

    if author is None:
        return books

    result = []
    for book in books:
        if book["author"] == author:
            result.append(book)
    return result

@router.get("/{id_book}")
def book_id(id_book: int) -> BookResponse:
    for book in book_list():
        if book["id"] == id_book:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

@router.post("", status_code=201)
def book_create(book: BookCreate) -> BookResponse:
    for existing_book in book_list():
        if existing_book["isbn"] == book.isbn:
            raise HTTPException(status_code=400, detail="This book's ISBN already exists")

    new_book = BookResponse(
        id = 1,
        title = book.title,
        author = book.author,
        year = book.year,
        isbn = book.isbn
    )

    return new_book

@router.put("/{id_book}")
def update_book_id(book: BookCreate, id_book: int) -> BookResponse:
    for current_book in book_list():
        if current_book["id"] == id_book:
            current_book["title"] = book.title
            current_book["author"] = book.author
            current_book["year"] = book.year
            current_book["isbn"] = book.isbn
            return current_book
    raise HTTPException(status_code=404, detail="Book not found")

@router.delete("/{id_book}")
def delete_book(id_book: int) -> None:
    book_list_copy = book_list()
    result = book_list_copy.copy()
    for book in book_list():
        if id_book == book["id"]:
            result.remove(book)
    if len(result) == len(book_list_copy):
        raise HTTPException(status_code=404, detail="Book not found")
    return {"detail": "Book removed successfully"}
