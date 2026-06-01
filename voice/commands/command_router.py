from datetime import datetime


class CommandRouter:
    async def route(self, command: str):
        return {
            "command": command,
            "route": "assigned",
            "timestamp": datetime.utcnow().isoformat()
        }


command_router = CommandRouter()