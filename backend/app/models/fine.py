from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from app.database import Base


class Fine(Base):

    __tablename__ = "fines"

    fine_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    transaction_id = Column(
        Integer,
        ForeignKey("transactions.transaction_id")
    )

    amount = Column(Integer)

    paid_amount = Column(Integer)

    fine_date = Column(Date)