from fastapi import FastAPI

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
def book_create(title: str, author: str):
    return {"title": title, "author": author}
