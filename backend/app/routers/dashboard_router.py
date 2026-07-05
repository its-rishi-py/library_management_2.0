from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.models.book import Book
from app.models.member import Member
from app.models.transaction import Transaction
from app.models.fine import Fine
from app.models.reading_session import ReadingSession

from app.services.database_service import get_db

router = APIRouter(

    prefix="/dashboard",

    tags=["Dashboard"]

)
@router.get("/stats")
def dashboard_stats(

    db: Session = Depends(get_db)

):

    total_books = db.query(Book).count()

    available_books = (
        db.query(Book)
        .filter(Book.status == "AVAILABLE")
        .count()
    )

    issued_books = (
        db.query(Book)
        .filter(Book.status == "ISSUED")
        .count()
    )

    reading_books = (
        db.query(Book)
        .filter(Book.status == "READING")
        .count()
    )

    total_members = db.query(Member).count()

    active_reading_sessions = (
        db.query(ReadingSession)
        .filter(ReadingSession.end_time == None)
        .count()
    )

    pending_fines = (
        db.query(Fine)
        .filter(Fine.paid_amount < Fine.amount)
        .count()
    )

    return {

        "total_books": total_books,

        "available_books": available_books,

        "issued_books": issued_books,

        "reading_books": reading_books,

        "total_members": total_members,

        "active_reading_sessions": active_reading_sessions,

        "pending_fines": pending_fines

    }
@router.get("/recent-transactions")
def recent_transactions(

    db: Session = Depends(get_db)

):

    transactions = (

        db.query(Transaction)

        .order_by(
            Transaction.transaction_id.desc()
        )

        .limit(10)

        .all()

    )

    return transactions
@router.get("/recent-reading")
def recent_reading(

    db: Session = Depends(get_db)

):

    sessions = (

        db.query(ReadingSession)

        .order_by(
            ReadingSession.session_id.desc()
        )

        .limit(10)

        .all()

    )

    return sessions
@router.get("/recent-fines")
def recent_fines(

    db: Session = Depends(get_db)

):

    fines = (

        db.query(Fine)

        .order_by(
            Fine.fine_id.desc()
        )

        .limit(10)

        .all()

    )

    return fines