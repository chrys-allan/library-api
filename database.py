from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

engine = create_engine("sqlite:///./library-api.db")
class Base(DeclarativeBase):
    pass

def get_db():
    """Provides a database session for each request.
    
    Uses 'with' to guarantee the session is closed after the request,
    even if an error occurs. The 'yield' pauses the function and delivers 
    the session to the route — when the route finishes, execution resumes 
    and 'with' closes the session automatically."""
    with Session(engine) as session:
        yield session
