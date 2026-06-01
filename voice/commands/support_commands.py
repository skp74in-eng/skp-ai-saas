class SupportCommands:
    async def resolve_ticket(self, ticket_id: str):
        return {
            "ticket_id": ticket_id,
            "status": "resolved"
        }


support_commands = SupportCommands()