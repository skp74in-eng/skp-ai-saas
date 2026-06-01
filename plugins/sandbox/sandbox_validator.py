class SandboxValidator:
    async def validate(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "valid": True,
            "status": "validated"
        }


sandbox_validator = SandboxValidator()