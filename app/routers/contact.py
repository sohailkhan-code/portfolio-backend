import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.contact import ContactCreate, ContactSubmitResponse
from app.services.contact_service import create_contact_message

logger = logging.getLogger("app.contact")

router = APIRouter(prefix="/api/contact", tags=["contact"])


@router.post("", response_model=ContactSubmitResponse, status_code=status.HTTP_201_CREATED)
def submit_contact_message(payload: ContactCreate, db: Session = Depends(get_db)):
    """
    Receives a contact form submission from the frontend and persists it
    to PostgreSQL. Matches the shape the React contact form already sends:
    { name, email, message }
    """
    try:
        create_contact_message(db, payload)
    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to save contact message")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not save your message right now. Please try again shortly.",
        )

    return ContactSubmitResponse(success=True, detail="Message received. Thank you!")
