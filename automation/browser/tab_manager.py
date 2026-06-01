class TabManager:
    async def create_tab(self):
        return {"status": "tab_created"}

    async def close_tab(self):
        return {"status": "tab_closed"}

tab_manager = TabManager()