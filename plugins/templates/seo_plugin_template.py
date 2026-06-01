from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class SEOPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="SEO Plugin")

    async def seo_audit(self, website: str):
        return {
            "website": website,
            "score": 90,
            "timestamp": datetime.utcnow().isoformat()
        }


seo_plugin_template = SEOPluginTemplate()