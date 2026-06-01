class RemoteControl:
    async def create_session(self):
        return {
            "session": "created",
            "status": "pending_authorization"
        }

remote_control = RemoteControl()