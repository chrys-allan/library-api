from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

DbDep = Annotated[Session, Depends(get_db)]
