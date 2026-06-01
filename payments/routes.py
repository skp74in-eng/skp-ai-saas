from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.session import get_db
from payments.stripe_client import StripeClient

router = APIRouter(prefix="/api/payments", tags=["Payments"])


@router.post("/create-checkout")
def create_checkout(data: dict, db: Session = Depends(get_db)):

    email = data.get("email")

    session = StripeClient.create_checkout_session(email)

    return {
        "success": True,
        "checkout_url": session.url
    }