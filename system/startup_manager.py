class StartupManager:
    async def register_startup_app(self, app_name: str):
        return {
            "application": app_name,
            "status": "registered"
        }


startup_manager = StartupManager()