class TempSecurity:
    async def scan(self, item: str):
        return {
            "item": item,
            "safe": True
        }

temp_security = TempSecurity()