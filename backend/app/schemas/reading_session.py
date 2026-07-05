from pydantic import BaseModel
from datetime import datetime


class ReadingSessionCreate(BaseModel):

    member_id: int
    book_id: int


class ReadingSessionResponse(BaseModel):

    session_id: int

    member_id: int

    book_id: int

    start_time: datetime

    end_time: datetime | None

    class Config:

        from_attributes = True