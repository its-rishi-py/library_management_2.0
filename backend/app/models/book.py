from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import Enum

from app.database import Base


class Book(Base):

    __tablename__ = "books"

    book_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(String(100))

    shelf_code = Column(String(10))

    author = Column(String(100))

    category = Column(String(50))

    published_date = Column(Date)

    arrival_date = Column(Date)

    status = Column(
        Enum(
            "AVAILABLE",
            "ISSUED",
            "READING"
        )
    )