class CommandMapper:
    async def map_command(self, command: str):
        return {
            "command": command,
            "mapped": True
        }

command_mapper = CommandMapper()