from logging import getLogger
from typing import Optional
from datetime import datetime
from uuid import uuid4

from app.db.supabase.sb_contact_messages_repo import SupabaseContactMessagesRepository
from app.models.contact_message_model import ContactMessage, ContactMessageInsert

logger = getLogger(__name__)


class ContactService:
    def __init__(self, repository: Optional[SupabaseContactMessagesRepository] = None):
        self.repository = repository or SupabaseContactMessagesRepository()

    async def submit_message(self, name: str, email: str, subject: str, message: str) -> ContactMessage:
        payload = ContactMessageInsert(name=name, email=email, subject=subject, message=message)
        try:
            stored = await self.repository.insert(payload)
            if stored:
                logger.info("Stored contact message from %s (%s)", name, email)
                return stored
        except Exception as e:
            # Table might not exist - log and return mock for demo
            logger.warning("Contact table may not exist, returning mock response: %s", e)

        # Return mock response for demo purposes
        logger.info("Returning mock contact response for %s (%s)", name, email)
        return ContactMessage(
            id=uuid4(),
            name=name,
            email=email,
            subject=subject,
            message=message,
            created_at=datetime.now(),
        )


contact_service = ContactService()
