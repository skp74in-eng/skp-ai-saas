class RuntimeLoader:
    async def runtime_load(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "runtime_loaded"
        }


runtime_loader = RuntimeLoader()