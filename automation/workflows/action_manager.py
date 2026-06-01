class ActionManager:
    async def register_action(self, action_name: str):
        return {
            "action": action_name,
            "status": "registered"
        }

action_manager = ActionManager()