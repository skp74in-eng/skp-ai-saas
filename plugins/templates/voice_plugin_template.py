from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class VoicePluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Voice Plugin")

    async def speech_to_text(self, audio: str):
        return {
            "audio": audio,
            "text": "converted text",
            "timestamp": datetime.utcnow().isoformat()
        }


voice_plugin_template = VoicePluginTemplate()