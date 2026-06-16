from pydantic import BaseModel
from datetime import date


class BookCreate(BaseModel):

    title: str
    shelf_code: str
    author: str
    category: str
    published_date: date
    arrival_date: date


class BookResponse(BookCreate):

    book_id: int
    status: str

    class Config:
        from_attributes = True