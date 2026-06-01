class SystemActions:
    async def action(self, name: str):
        return {
            "action": name,
            "status": "requested"
        }

system_actions = SystemActions()