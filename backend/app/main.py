from fastapi import FastAPI
from app.database import engine
from app.routers.book_router import router as book_router
from app.models.book import Book
from app.models.member import Member
from app.models.transaction import Transaction
from app.routers.transaction_router import router as transaction_router
from app.routers.member_router import router as member_router
from app.models.fine import Fine
from app.database import Base
from app.database import engine
from app.routers.fine_router import router as fine_router
from app.models.reading_session import ReadingSession
from app.routers.reading_router import router as reading_router
from app.routers.dashboard_router import router as dashboard_router
app = FastAPI(
    title="Library Management System",
    version="1.0.0"
)
app.include_router(transaction_router)
app.include_router(member_router)
Base.metadata.create_all(bind=engine)
app.include_router(book_router)
app.include_router(fine_router)
app.include_router(reading_router)
app.include_router(dashboard_router)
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
