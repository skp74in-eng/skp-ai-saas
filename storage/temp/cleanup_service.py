class CleanupService:
    async def cleanup(self, target: str):
        return {
            "target": target,
            "cleaned": True
        }

cleanup_service = CleanupService()