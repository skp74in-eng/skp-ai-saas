import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class VoiceCommandProcessor:

    def __init__(self):

        self.commands = {
            "open browser": "Launching browser...",
            "shutdown system": "System shutdown initiated...",
            "play music": "Playing music...",
            "open youtube": "Opening YouTube..."
        }

    def execute_command(
        self,
        voice_text: str
    ):

        voice_text = voice_text.lower()

        for command, action in self.commands.items():

            if command in voice_text:

                logger.info(
                    f"Voice command executed: {command}"
                )

                return {
                    "command": command,
                    "action": action,
                    "executed_at": datetime.utcnow().isoformat()
                }

        return {
            "command": None,
            "action": "Unknown command"
        }