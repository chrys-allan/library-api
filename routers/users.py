from fastapi import APIRouter
from schemas.users import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])

@router.post(
    "/users",
    status_code=201,
    summary="Create one user",
    description="Creates a new user and returns it."
)
def user_create(user: UserCreate) -> UserResponse:
    return UserResponse(
        id = 1,
        name = user.name,
        email = user.email,
    )
