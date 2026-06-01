from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class AIPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="AI Plugin")

    async def process_ai_request(self, prompt: str):
        return {
            "prompt": prompt,
            "response": f"AI Generated Response for {prompt}",
            "timestamp": datetime.utcnow().isoformat()
        }


ai_plugin_template = AIPluginTemplate()