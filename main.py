from fastapi import FastAPI
from routers import users, book
from schemas import BookCreate, BookResponse, UserCreate, UserResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Library API", "version": "1.0"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
