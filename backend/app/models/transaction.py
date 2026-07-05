from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import Enum
from sqlalchemy import ForeignKey

from app.database import Base


class Transaction(Base):

    __tablename__ = "transactions"

    transaction_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    book_id = Column(
        Integer,
        ForeignKey("books.book_id")
    )

    member_id = Column(
        Integer,
        ForeignKey("members.member_id")
    )

    issue_date = Column(Date)

    due_date = Column(Date)

    return_date = Column(Date)

    status = Column(
        Enum(
            "ISSUED",
            "RETURNED"
        )
    )