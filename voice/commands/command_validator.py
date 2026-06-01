class CommandValidator:
    async def validate(self, command: str):
        valid = len(command.strip()) > 0

        return {
            "command": command,
            "valid": valid
        }


command_validator = CommandValidator()