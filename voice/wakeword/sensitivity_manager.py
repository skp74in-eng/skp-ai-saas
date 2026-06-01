class SensitivityManager:
    async def set_sensitivity(self, level: float):
        return {
            "sensitivity": level,
            "status": "updated"
        }


sensitivity_manager = SensitivityManager()