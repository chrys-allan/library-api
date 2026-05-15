from fastapi import APIRouter
from services import user_service
from schemas.users import UserCreate, UserResponse

from dependencies import DbDep

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "",
    response_model=UserResponse,
    status_code=201,
    summary="Create one user",
    description="Creates a new user and returns it.",
)
def create_user(user: UserCreate, db: DbDep):
    return user_service.add_user(db, user)
