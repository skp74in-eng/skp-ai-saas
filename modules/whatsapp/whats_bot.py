from modules.whatsapp.sender import WhatsAppSender
from modules.whatsapp.auto_reply import WhatsAppAutoReply
from modules.whatsapp.reader import WhatsAppReader
from modules.whatsapp.contact_manager import WhatsAppContactManager

import logging

logger = logging.getLogger(__name__)


class WhatsAppBot:

    def __init__(self):

        self.sender = WhatsAppSender()
        self.auto_reply = WhatsAppAutoReply()
        self.reader = WhatsAppReader()
        self.contacts = WhatsAppContactManager()

    async def process_message(
        self,
        sender: str,
        message: str
    ):

        incoming = await self.reader.receive_message(
            sender,
            message
        )

        reply = await self.auto_reply.generate_reply(
            message
        )

        send_result = await self.sender.send_text(
            sender,
            reply
        )

        logger.info(f"Bot processed message from {sender}")

        return {
            "incoming": incoming,
            "reply": reply,
            "send_result": send_result
        }

    async def register_contact(
        self,
        name: str,
        phone: str
    ):

        return await self.contacts.add_contact(
            name,
            phone
        )

    async def list_contacts(self):

        return await self.contacts.get_contacts()