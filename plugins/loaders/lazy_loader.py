class LazyLoader:
    async def lazy_load(self, module_name: str):
        return {
            "module": module_name,
            "status": "lazy_loaded"
        }


lazy_loader = LazyLoader()