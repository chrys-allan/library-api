from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from config import settings

# connect_args={"check_same_thread": False}
# SQLite-specific. By default, SQLite refuses connections from threads
# other than the one that opened the database. Since FastAPI handles
# requests across threads, we disable this check.
# NOT needed for PostgreSQL, MySQL, or other production databases.
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},
)

# `SessionLocal` is a session factory: each call to `SessionLocal()` produces
# a new Session bound to our engine.
# - `autocommit=False`: we control when changes are persisted via explicit
#   `db.commit()`. Prevents accidental writes to the database.
# - `autoflush=False`: disables automatic flushes before queries. Reduces
#   "magic" behavior and makes debugging easier.
# - `bind=engine`: ties this factory to our database engine.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Base(DeclarativeBase):
    pass
