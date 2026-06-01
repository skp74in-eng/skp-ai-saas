class AutomationReplay:
    async def replay(self, recording_id: str):
        return {
            "recording_id": recording_id,
            "status": "replaying"
        }

automation_replay = AutomationReplay()