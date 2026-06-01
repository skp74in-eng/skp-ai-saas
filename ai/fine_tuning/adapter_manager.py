class AdapterManager:
    async def load_adapter(self, adapter_name: str):
        return {
            "adapter": adapter_name,
            "status": "loaded"
        }


adapter_manager = AdapterManager()