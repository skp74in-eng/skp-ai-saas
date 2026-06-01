import asyncio
from modules.whatsapp.sender import WhatsAppSender


class WhatsAppBulkMessaging:

    def __init__(self):

        self.sender = WhatsAppSender()

    async def send_bulk_messages(
        self,
        phone_numbers: list,
        message: str
    ):

        tasks = []

        for phone in phone_numbers:

            tasks.append(
                self.sender.send_text(
                    phone,
                    message
                )
            )

        results = await asyncio.gather(*tasks)

        return results