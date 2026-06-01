class HashtagAnalyzer:
    async def analyze(self, hashtags: list):
        return {
            "hashtags": hashtags,
            "count": len(hashtags)
        }


hashtag_analyzer = HashtagAnalyzer()