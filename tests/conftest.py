import pytest

from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker

from fastapi.testclient import TestClient

from database import Base
from models.books import Book # noqa: F401
from models.users import User # noqa: F401

from main import app
from dependencies import get_db


@pytest.fixture
def db_session():
    # 1. create engine in memory (special URL)
    engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    # StaticPool forces SQLite in-memory to reuse the same connection,
    # so tables created with create_all are visible in test queries
    poolclass=StaticPool,
    )

    # 2. create tables in this engine
    Base.metadata.create_all(bind=engine)

    # 3. create session factory linked to this engine
    TestSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )

    # 4. create the session
    session = TestSessionLocal()

    # 5. deliver to test (yield, same as get_db)
    yield session

    # 6. clean session
    session.close()

@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    # 2. register the replacement
    app.dependency_overrides[get_db] = override_get_db

    # 3. deliver the TestClient to the test
    yield TestClient(app)

    # 4. clean the replacement
    app.dependency_overrides.clear()

@pytest.fixture
def book_data() -> dict:
    return {
        "title": "Abacate",
        "author": "Vencido",
        "year": 2020,
        "isbn": "1234567890"
    }
