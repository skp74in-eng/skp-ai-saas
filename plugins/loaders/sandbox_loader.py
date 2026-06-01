class SandboxLoader:
    async def sandbox_execute(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "environment": "sandbox",
            "status": "safe_execution"
        }


sandbox_loader = SandboxLoader()