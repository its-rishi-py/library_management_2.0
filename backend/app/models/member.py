from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import Enum

from app.database import Base


class Member(Base):

    __tablename__ = "members"

    member_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String(100))

    phone = Column(String(15))

    age = Column(Integer)

    gender = Column(
        Enum(
            "M",
            "F",
            "O"
        )
    )

    email = Column(String(100))

    card_issue_date = Column(Date)

    card_expiry_date = Column(Date)