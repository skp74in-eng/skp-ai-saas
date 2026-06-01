class SupportBot:
    async def create_ticket(self, issue: str):
        return {
            "issue": issue,
            "status": "ticket_created"
        }

support_bot = SupportBot()