from sqlalchemy.orm import Session

from app.models.message import ContactMessage
from app.schemas.contact import ContactCreate


def create_contact_message(db: Session, payload: ContactCreate) -> ContactMessage:
    message = ContactMessage(
        name=payload.name.strip(),
        email=payload.email.strip().lower(),
        message=payload.message.strip(),
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message
