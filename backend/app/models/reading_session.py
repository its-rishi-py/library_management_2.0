from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import TIMESTAMP
from sqlalchemy import text

from app.database import Base


class ReadingSession(Base):

    __tablename__ = "reading_sessions"

    session_id = Column(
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

    start_time = Column(DateTime)

    end_time = Column(DateTime)

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )