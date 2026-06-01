class DesktopUtils:
    async def health_check(self):
        return {
            "desktop": "healthy"
        }

desktop_utils = DesktopUtils()