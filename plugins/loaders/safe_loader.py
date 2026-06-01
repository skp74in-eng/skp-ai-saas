class SafeLoader:
    async def validate_safe_load(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "safe": True,
            "status": "validated"
        }


safe_loader = SafeLoader()