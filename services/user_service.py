from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from models.users import User
from schemas.users import UserCreate


def add_user(db: Session, data: UserCreate) -> User:
    # Validate emial uniqueness
    existing_email = db.execute(
        select(User).where(User.email == data.email)
        ).scalar_one_or_none()

    if existing_email:
        raise HTTPException(status_code=400, detail="E-mail already in use")

    new_user = User(**data.model_dump())

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
