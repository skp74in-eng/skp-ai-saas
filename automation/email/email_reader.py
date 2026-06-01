class EmailReader:
    async def fetch_emails(self):
        return {
            "emails": [],
            "count": 0
        }


email_reader = EmailReader()