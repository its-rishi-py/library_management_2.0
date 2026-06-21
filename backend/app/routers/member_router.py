from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.models.member import Member
from app.schemas.member import MemberCreate
from app.services.database_service import get_db

router = APIRouter(
    prefix="/members",
    tags=["Members"]
)
@router.get("/")
def get_members(
    db: Session = Depends(get_db)
):

    members = db.query(Member).all()

    return members
@router.post("/")
def create_member(
    member: MemberCreate,
    db: Session = Depends(get_db)
):

    new_member = Member(

        name=member.name,
        phone=member.phone,
        age=member.age,
        gender=member.gender,
        email=member.email,
        card_issue_date=member.card_issue_date,
        card_expiry_date=member.card_expiry_date
    )

    db.add(new_member)

    db.commit()

    db.refresh(new_member)

    return new_member
@router.get("/{member_id}")
def get_member(
    member_id: int,
    db: Session = Depends(get_db)
):

    member = (
        db.query(Member)
        .filter(Member.member_id == member_id)
        .first()
    )

    return member
@router.put("/{member_id}")
def update_member(
    member_id: int,
    updated_member: MemberCreate,
    db: Session = Depends(get_db)
):

    member = (
        db.query(Member)
        .filter(Member.member_id == member_id)
        .first()
    )

    if not member:

        return {
            "message": "Member not found"
        }

    member.name = updated_member.name
    member.phone = updated_member.phone
    member.age = updated_member.age
    member.gender = updated_member.gender
    member.email = updated_member.email
    member.card_issue_date = updated_member.card_issue_date
    member.card_expiry_date = updated_member.card_expiry_date

    db.commit()

    db.refresh(member)

    return member
@router.delete("/{member_id}")
def delete_member(
    member_id: int,
    db: Session = Depends(get_db)
):

    member = (
        db.query(Member)
        .filter(Member.member_id == member_id)
        .first()
    )

    if not member:

        return {
            "message": "Member not found"
        }

    db.delete(member)

    db.commit()

    return {
        "message": "Member deleted successfully"
    }
