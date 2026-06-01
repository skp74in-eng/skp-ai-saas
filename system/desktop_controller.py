class DesktopController:
    async def refresh(self):
        return {
            "desktop": "refreshed"
        }

    async def lock(self):
        return {
            "desktop": "locked"
        }


desktop_controller = DesktopController()