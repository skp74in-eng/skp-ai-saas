class CustomWakeword:
    async def create(self, keyword: str):
        return {
            "keyword": keyword,
            "status": "custom_wakeword_created"
        }


custom_wakeword = CustomWakeword()