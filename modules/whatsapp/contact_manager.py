import logging

logger = logging.getLogger(__name__)


class WhatsAppContactManager:

    def __init__(self):

        self.contacts = {}

    async def add_contact(
        self,
        name: str,
        phone: str
    ):

        self.contacts[phone] = name

        logger.info(f"Contact added: {name}")

        return {
            "success": True
        }

    async def remove_contact(
        self,
        phone: str
    ):

        if phone in self.contacts:
            del self.contacts[phone]

        return {
            "success": True
        }

    async def get_contacts(self):

        return self.contacts