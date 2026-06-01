class DynamicLoader:
    async def dynamic_import(self, module_name: str):
        return {
            "module": module_name,
            "status": "dynamically_loaded"
        }


dynamic_loader = DynamicLoader()