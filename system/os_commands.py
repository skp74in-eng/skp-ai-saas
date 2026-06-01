class OSCommands:
    async def execute(self, command: str):
        return {
            "command": command,
            "status": "validated"
        }


os_commands = OSCommands()