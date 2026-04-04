# Library API

## 📖 About
API that creates and manages Books and creates Users.

## 🚀 How to run
1. Create a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `uvicorn main:app --reload`
4. Access: `http://127.0.0.1:8000/docs`

## 📌 Available routes

### Books
| Method | Route | Description |
|--------|-------|-------------|
| GET | /books | List all books |
| GET | /books/{id} | Get book by ID |
| POST | /books | Create a book |
| PUT | /books/{id} | Update a book |
| DELETE | /books/{id} | Delete a book |

### Users
| Method | Route | Description |
|--------|-------|-------------|
| POST | /users | Create a user |

## 🛠️ Technologies
FastAPI (APIRouter and HTTPException), Pydantic (Base Model), Typing(Optional), Python, Uvicorn