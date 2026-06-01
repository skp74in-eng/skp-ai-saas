class TriggerManager:
    async def register_trigger(self, trigger_name: str):
        return {
            "trigger": trigger_name,
            "status": "registered"
        }

trigger_manager = TriggerManager()