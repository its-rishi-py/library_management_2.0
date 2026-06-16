from fastapi import APIRouter
from fastapi import Depends
from app.schemas.book import BookCreate
from sqlalchemy.orm import Session

from app.models.book import Book
from app.services.database_service import get_db

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.get("/")
def get_books(
    db: Session = Depends(get_db)
):

    books = db.query(Book).all()

    return books

@router.post("/")
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):

    new_book = Book(

        title=book.title,
        shelf_code=book.shelf_code,
        author=book.author,
        category=book.category,
        published_date=book.published_date,
        arrival_date=book.arrival_date,
        status="AVAILABLE"
    )

    db.add(new_book)

    db.commit()

    db.refresh(new_book)

    return new_book
@router.get("/{book_id}")
def get_book(
    book_id: int,
    db: Session = Depends(get_db)
):

    book = (
        db.query(Book)
        .filter(Book.book_id == book_id)
        .first()
    )

    return book
@router.put("/{book_id}")
def update_book(
    book_id: int,
    updated_book: BookCreate,
    db: Session = Depends(get_db)
):

    book = (
        db.query(Book)
        .filter(Book.book_id == book_id)
        .first()
    )

    if not book:
        return {
            "message": "Book not found"
        }

    book.title = updated_book.title
    book.shelf_code = updated_book.shelf_code
    book.author = updated_book.author
    book.category = updated_book.category
    book.published_date = updated_book.published_date
    book.arrival_date = updated_book.arrival_date

    db.commit()
    db.refresh(book)

    return book
@router.delete("/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db)
):

    book = (
        db.query(Book)
        .filter(Book.book_id == book_id)
        .first()
    )

    if not book:
        return {
            "message": "Book not found"
        }

    db.delete(book)
    db.commit()

    return {
        "message": "Book deleted successfully"
    }