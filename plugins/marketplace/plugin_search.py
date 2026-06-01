class PluginSearch:
    def __init__(self):
        self.search_engine = "enterprise_search"

    async def search(self, keyword: str):
        return {
            "keyword": keyword,
            "results": [],
            "engine": self.search_engine
        }


plugin_search = PluginSearch()