from fastapi import APIRouter
from schemas.users import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/users", status_code=201)
def user_create(user: UserCreate) -> UserResponse:
    return UserResponse(
        id = 1,
        name = user.name,
        email = user.email,
    )
