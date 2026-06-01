from datetime import datetime


class PluginReviews:
    def __init__(self):
        self.reviews = []

    async def add_review(self, plugin: str, review: str):
        data = {
            "plugin": plugin,
            "review": review,
            "created_at": datetime.utcnow().isoformat()
        }
        self.reviews.append(data)
        return data


plugin_reviews = PluginReviews()