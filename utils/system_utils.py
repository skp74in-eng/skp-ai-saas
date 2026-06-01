import platform

class SystemUtils:
    async def info(self):
        return {
            "system": platform.system(),
            "release": platform.release()
        }

system_utils = SystemUtils()