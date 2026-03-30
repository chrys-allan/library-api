from fastapi import FastAPI
from schemas import BookCreate, BookResponse, UserCreate, UserResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Library API", "version": "1.0"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/books")
def book_list():
    return [
        {"id": 1, "title": "Little Prince", "author": "Antoine de Saint-Exupéry"},
        {"id": 2, "title": "Percy Jackson (The Lightning Thief)", "author": "Rick Riordan"},
        {"id": 3, "title": "Harry Potter - Goblet of Fire", "author": "J.K. Rowling"}
        ]

@app.post("/books", status_code=201)
def book_create(book: BookCreate) -> BookResponse:
    return BookResponse(
        id = 1,
        title = book.title,
        author = book.author,
        year = book.year,
        isbn = book.isbn
    )

@app.post("/users", status_code = 201)
def user_create(user: UserCreate) -> UserResponse:
    return UserResponse(
        id = 1,
        name = user.name,
        email = user.email,
    )
