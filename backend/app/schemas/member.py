from pydantic import BaseModel
from datetime import date


class MemberCreate(BaseModel):

    name: str
    phone: str
    age: int
    gender: str
    email: str
    card_issue_date: date
    card_expiry_date: date


class MemberResponse(MemberCreate):

    member_id: int

    class Config:
        from_attributes = True