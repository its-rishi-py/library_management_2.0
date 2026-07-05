from fastapi import APIRouter
from datetime import date
from datetime import timedelta

from fastapi import Depends

from sqlalchemy.orm import Session

from app.models.transaction import Transaction
from app.models.book import Book

from app.schemas.transaction import TransactionCreate
from app.models.fine import Fine
from app.services.database_service import get_db
router = APIRouter(

    prefix="/transactions",

    tags=["Transactions"]

)
@router.post("/issue")
def issue_book(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):

    book = (
        db.query(Book)
        .filter(Book.book_id == transaction.book_id)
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

    new_transaction = Transaction(

        book_id=transaction.book_id,

        member_id=transaction.member_id,

        issue_date=date.today(),

        due_date=date.today() + timedelta(days=7),

        status="ISSUED"
    )

    book.status = "ISSUED"

    db.add(new_transaction)

    db.commit()

    db.refresh(new_transaction)

    return new_transaction 
@router.post("/return/{transaction_id}")
def return_book(
    transaction_id: int,
    db: Session = Depends(get_db)
):

    transaction = (
        db.query(Transaction)
        .filter(Transaction.transaction_id == transaction_id)
        .first()
    )

    if not transaction:

        return {
            "message": "Transaction not found"
        }

    if transaction.status == "RETURNED":

        return {
            "message": "Book already returned"
        }

    book = (
        db.query(Book)
        .filter(Book.book_id == transaction.book_id)
        .first()
    )

    transaction.return_date = date.today()
    late_days = (
    transaction.return_date -
    transaction.due_date).days
    FINE_PER_DAY = 20
    if late_days > 0:
        fine_amount = late_days * FINE_PER_DAY
        new_fine = Fine(
   
        transaction_id=transaction.transaction_id,

        amount=fine_amount,

        paid_amount=0,

        fine_date=date.today()
        
    )
        db.add(new_fine)

     

    transaction.status = "RETURNED"

    book.status = "AVAILABLE"

    db.commit()

    db.refresh(transaction)

    return transaction
@router.get("/")
def get_transactions(
    db: Session = Depends(get_db)
):

    transactions = db.query(Transaction).all()

    return transactions
@router.get("/{transaction_id}")
def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):

    transaction = (
        db.query(Transaction)
        .filter(
            Transaction.transaction_id == transaction_id
        )
        .first()
    )

    if not transaction:

        return {
            "message": "Transaction not found"
        }

    return transaction