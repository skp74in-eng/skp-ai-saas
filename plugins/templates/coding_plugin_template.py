from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class CodingPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Coding Plugin")

    async def generate_code(self, language: str):
        return {
            "language": language,
            "generated_code": "print('Hello World')",
            "timestamp": datetime.utcnow().isoformat()
        }


coding_plugin_template = CodingPluginTemplate()