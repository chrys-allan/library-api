# 📚 Library API

![CI](https://github.com/chrys-allan/library-api/actions/workflows/ci.yml/badge.svg)

A RESTful API for managing books and users, built with FastAPI and SQLAlchemy.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red)

## 📖 About

Library API is a CRUD application that allows you to create, read, update and delete books and users.
It uses SQLite as the database with SQLAlchemy ORM for data persistence, and Alembic for database migrations.

### Features
- Full CRUD operations for books
- Filter books by author, year, or title (partial match)
- ISBN duplicate validation
- User creation
- Auto-generated API documentation (Swagger UI)

## ⚙️ Environment variables

Configuration is loaded from a `.env` file at the project root using
`pydantic-settings`. Copy the example file and adjust values as needed:

```bash
cp .env.example .env
```

Required variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | SQLAlchemy connection string | `sqlite:///./library-api.db` |

⚠️ **Never commit your `.env` file.** It is listed in `.gitignore` because
it may contain secrets. Use `.env.example` to document required keys
without exposing actual values.

## 🧪 Testing

Run tests using pytest:

```bash
pytest -v
```

Run with coverage report:

```bash
pytest --cov=. -v
```

## 📮 API testing with Postman

A Postman collection is available in the `postman/` folder for manual API testing.

### Import

1. Open Postman
2. Click **Import** and select both files:
   - `postman/library-api.postman_collection.json`
   - `postman/library-api.postman_environment.json`
3. Select the `Library API Local` environment in the top-right dropdown
4. Start the API locally (via `uvicorn` or `docker-compose up`)
5. Send requests from the collection

### Endpoints covered

- List, get, create, update and delete books
- Create users

## 🚀 How to run

### Prerequisites
- Python 3.13
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/chrys-allan/library-api.git
cd library-api

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

### Access
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc


### With Docker

Build the image:

```bash
docker build -t library-api .
```

Run the container:

```bash
docker run -p 8000:8000 -e DATABASE_URL=sqlite:///./library-api.db library-api
```

Then access http://localhost:8000/docs

## 📌 Available routes

### Books

| Method | Route | Description |
|--------|-------|-------------|
| GET | /books | List all books (filterable by `?author=`, `?year=`, `?title=`) |
| GET | /books/{id} | Get a book by ID |
| POST | /books | Create a book (validates duplicate ISBN) |
| PUT | /books/{id} | Update a book |
| DELETE | /books/{id} | Delete a book |

### User

| Method | Route | Description |
|--------|-------|-------------|
| POST | /users | Create a user |

## 🗂️ Project structure

```
library-api/
├── .github/workflows/ci.yml  # CI: ruff + pytest on every push and PR
├── main.py                   # FastAPI app entry point
├── config.py                 # Application settings (pydantic-settings)
├── database.py               # Database engine and session factory
├── dependencies.py           # FastAPI dependencies (get_db, DbDep, BookDep)
├── models/                   # SQLAlchemy models (Book, User)
├── schemas/                  # Pydantic schemas
├── routers/                  # Book and user routes
├── services/                 # Business logic
├── migrations/               # Alembic migrations
├── tests/                    # pytest suite
├── postman/                  # Postman collection and environment
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml            # Tool configuration
├── requirements.txt
└── .env.example
```

## 🗄️ Database

This project uses **SQLite** for local development with **SQLAlchemy 2.0** as the ORM.

The database file (`library-api.db`) is generated automatically when you run the application.
It is not committed to the repository (listed in `.gitignore`).

### Migrations

Database migrations are managed with **Alembic**:

```bash
# Initialize (already done)
alembic init migrations

# Create a new migration after model changes
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

## 🛠️ Technologies

- **FastAPI** — Web framework
- **SQLAlchemy 2.0** — ORM
- **Pydantic** — Data validation
- **Alembic** — Database migrations
- **SQLite** — Database
- **Uvicorn** — ASGI server
- **pytest** — Testing
- **Ruff** — Linting
- **Docker** — Containerization
- **GitHub Actions** — Continuous integration

## 📝 License

This project is for learning purposes.