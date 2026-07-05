from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.models.fine import Fine
from app.schemas.fine import FinePayment
from app.services.database_service import get_db

router = APIRouter(

    prefix="/fines",

    tags=["Fines"]

)
@router.get("/")
@router.get("/")
def get_fines(
    db: Session = Depends(get_db)
):

    return db.query(Fine).all()

@router.get("/{fine_id}")
def get_fine(
    fine_id: int,
    db: Session = Depends(get_db)
):

    fine = db.query(Fine).filter(
        Fine.fine_id == fine_id
    ).first()

    if not fine:

        return {
            "message": "Fine not found"
        }

    return fine
    
@router.post("/pay/{fine_id}")
def pay_fine(
    fine_id: int,
    payment: FinePayment,
    db: Session = Depends(get_db)
):

    fine = db.query(Fine).filter(
        Fine.fine_id == fine_id
    ).first()

    if not fine:

        return {
            "message": "Fine not found"
        }

    if fine.paid_amount + payment.amount > fine.amount:

        return {
            "message": "Payment exceeds fine amount"
        }

    fine.paid_amount += payment.amount

    db.commit()

    db.refresh(fine)

    return fine