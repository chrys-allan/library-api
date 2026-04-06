from fastapi import FastAPI
from routers import users, books
from database import Base, engine

app = FastAPI()

app.include_router(users.router)
app.include_router(books.router)

@app.get("/")
def read_root():
    return {"message": "Library API", "version": "1.0"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

Base.metadata.create_all(bind=engine)
