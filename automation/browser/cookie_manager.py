class CookieManager:
    async def save_cookie(self, cookie: dict):
        return {"status": "saved", "cookie": cookie}

cookie_manager = CookieManager()