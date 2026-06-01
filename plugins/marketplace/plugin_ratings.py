class PluginRatings:
    def __init__(self):
        self.ratings = {}

    async def rate_plugin(self, plugin: str, rating: int):
        self.ratings[plugin] = rating
        return {
            "plugin": plugin,
            "rating": rating
        }


plugin_ratings = PluginRatings()