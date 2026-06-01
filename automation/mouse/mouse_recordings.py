class MouseRecordings:
    async def start_recording(self):
        return {
            "status": "recording_started"
        }

mouse_recordings = MouseRecordings()