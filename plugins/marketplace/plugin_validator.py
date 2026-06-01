class PluginCategories:
    def __init__(self):
        self.categories = [
            "AI",
            "Automation",
            "Analytics",
            "Voice",
            "Finance",
            "SEO"
        ]

    async def get_categories(self):
        return self.categories


plugin_categories = PluginCategories()