from datetime import datetime
from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.models.reading_session import ReadingSession
from app.models.book import Book
from app.schemas.reading_session import ReadingSessionCreate

from app.services.database_service import get_db

router = APIRouter(

    prefix="/reading",

    tags=["Reading Sessions"]

)


@router.get("/")
def get_reading_sessions(
    db: Session = Depends(get_db)
):
    sessions = db.query(ReadingSession).all()
    return sessions
@router.get("/{session_id}")
def get_reading_session(
    session_id: int,
    db: Session = Depends(get_db)
):

    session = (
        db.query(ReadingSession)
        .filter(
            ReadingSession.session_id == session_id
        )
        .first()
    )

    if not session:

        return {
            "message": "Reading session not found"
        }

    return session
@router.post("/start")
def start_reading(

    session: ReadingSessionCreate,

    db: Session = Depends(get_db)

):

    book = (
        db.query(Book)
        .filter(Book.book_id == session.book_id)
        .first()
    )

    if not book:

        return {
            "message": "Book not found"
        }

    if book.status != "AVAILABLE":

        return {
            "message": "Book is not available"
        }

    new_session = ReadingSession(

        member_id=session.member_id,

        book_id=session.book_id,

        start_time=datetime.now()
    )

    book.status = "READING"

    db.add(new_session)

    db.commit()

    db.refresh(new_session)

    return new_session
@router.post("/end/{session_id}")
def end_reading(

    session_id: int,

    db: Session = Depends(get_db)

):

    session = (

        db.query(ReadingSession)

        .filter(
            ReadingSession.session_id == session_id
        )

        .first()

    )

    if not session:

        return {

            "message": "Reading session not found"

        }

    if session.end_time:

        return {

            "message": "Reading session already ended"

        }

    book = (

        db.query(Book)

        .filter(
            Book.book_id == session.book_id
        )

        .first()

    )

    session.end_time = datetime.now()

    book.status = "AVAILABLE"

    db.commit()

    db.refresh(session)

    return session