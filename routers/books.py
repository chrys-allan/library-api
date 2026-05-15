from fastapi import APIRouter

from dependencies import DbDep, BookDep
from schemas.books import BookCreate, BookResponse
from services import book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.get(
    "",
    response_model=list[BookResponse],
    summary="List all books",
    description="Returns all books. Can be filtered by author using query parameter.",
)
def list_book_route(
    db: DbDep,
    author: str | None = None,
    year: int | None = None,
    title: str | None = None,
):
    return book_service.list_all(db, author, year, title)


@router.get(
    "/{id_book}",
    response_model=BookResponse,
    summary="Search book by ID",
    description="List books by filtering from their IDs.",
)
def get_book(book: BookDep):
    return book


@router.post(
    "",
    response_model=BookResponse,
    summary="Create one book",
    description="Creates a new book. Returns 400 if ISBN already exists.",
    status_code=201,
)
def create_book(data: BookCreate, db: DbDep):
    return book_service.create_book(db, data)


@router.put(
    "/{id_book}",
    response_model=BookResponse,
    summary="Update book's values",
    description="Search books by ID and update its values. Returns 404 if book not found.",
)
def update_book(book: BookDep, data: BookCreate, db: DbDep):
    return book_service.update_book(db, book, data)


@router.delete(
    "/{id_book}",
    summary="Delete one book",
    description="Search books by ID and delete it from the book list. "
    "Returns 404 if book not found.",
    status_code=204,
)
def delete_book(book: BookDep, db: DbDep) -> None:
    return book_service.delete_book(db, book)
