from fastapi import FastAPI, HTTPException
from schemas import BookCreate, BookResponse, UserCreate, UserResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Library API", "version": "1.0"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/books")
def book_list(author: str = None) -> list[BookResponse]:
    list = [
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
        return list

    result = []
    for book in list:
        if book["author"] == author:
            result.append(book)
    return result

@app.get("/books/{id_book}")
def book_id(id_book: int) -> BookResponse:
    for book in book_list():
        if book["id"] == id_book:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

@app.post("/books", status_code=201)
def book_create(book: BookCreate) -> BookResponse:
    new_book = BookResponse(
        id = 1,
        title = book.title,
        author = book.author,
        year = book.year,
        isbn = book.isbn
    )
    for existing_book in book_list():
        if existing_book["isbn"] == book.isbn:
            raise HTTPException(status_code=400, detail="This book's ISBN already exists")
    return new_book

@app.post("/users", status_code=201)
def user_create(user: UserCreate) -> UserResponse:
    return UserResponse(
        id = 1,
        name = user.name,
        email = user.email,
    )

@app.put("/books/{id_book}")
def update_book_id(book: BookCreate, id_book: int) -> BookResponse:
    for current_book in book_list():
        if current_book["id"] == id_book:
            current_book["title"] = book.title
            current_book["author"] = book.author
            current_book["year"] = book.year
            current_book["isbn"] = book.isbn
            return current_book
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{id_book}")
def delete_book(id_book: int) -> BookResponse:
    result = []
    for book in book_list():
        if id_book != book["id"]:
            result.append(book)
    return {"detail": "Book removed successfully"}