class SourceManager:
    async def manage_sources(self):
        return {
            "sources": [],
            "status": "managed"
        }


source_manager = SourceManager()