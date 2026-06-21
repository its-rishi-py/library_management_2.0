from fastapi import FastAPI
from app.database import engine
from app.routers.book_router import router as book_router
from app.models.book import Book
from app.models.member import Member
from app.routers.member_router import router as member_router
app = FastAPI(
    title="Library Management System",
    version="1.0.0"
)
app.include_router(member_router)

app.include_router(book_router)
@app.get("/")
def home():
    return {
        "message": "Library Management API Running"
    }

@app.get("/db-test")
def test_db():

    try:
        connection = engine.connect()
        connection.close()

        return {
            "status": "Database Connected"
        }

    except Exception as e:

        return {
            "error": str(e)
        }