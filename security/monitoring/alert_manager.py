class AlertManager:
    async def create_alert(self, title: str):
        return {
            "alert": title,
            "status": "created"
        }

alert_manager = AlertManager()