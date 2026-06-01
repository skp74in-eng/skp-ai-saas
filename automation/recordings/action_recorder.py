from datetime import datetime

class ActionRecorder:
    async def record_action(self, action: str):
        return {
            "action": action,
            "recorded_at": datetime.utcnow().isoformat()
        }

action_recorder = ActionRecorder()