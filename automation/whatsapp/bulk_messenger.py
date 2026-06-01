class BulkMessenger:
    async def validate_batch(self, count: int):
        return {
            "count": count,
            "status": "validated"
        }

bulk_messenger = BulkMessenger()