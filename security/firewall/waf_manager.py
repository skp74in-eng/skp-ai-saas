class WAFManager:
    async def initialize(self):
        return {
            "waf": "enabled"
        }

waf_manager = WAFManager()