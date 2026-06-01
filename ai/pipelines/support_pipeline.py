class SupportPipeline:
    async def handle_ticket(self, ticket_id: str):
        return {
            "ticket": ticket_id,
            "status": "resolved"
        }


support_pipeline = SupportPipeline()