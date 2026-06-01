class BulkEmail:
    async def validate_campaign(
        self,
        recipients: list
    ):
        return {
            "recipients": len(recipients),
            "status": "validated"
        }


bulk_email = BulkEmail()