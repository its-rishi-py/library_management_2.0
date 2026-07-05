from pydantic import BaseModel
from datetime import date


class TransactionCreate(BaseModel):

    book_id: int
    member_id: int


class TransactionResponse(BaseModel):

    transaction_id: int

    book_id: int

    member_id: int

    issue_date: date

    due_date: date

    return_date: date | None

    status: str

    class Config:

        from_attributes = True