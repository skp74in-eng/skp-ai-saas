class KeywordMatcher:
    async def match(self, text: str, keyword: str):
        return {
            "text": text,
            "keyword": keyword,
            "matched": keyword.lower() in text.lower()
        }


keyword_matcher = KeywordMatcher()