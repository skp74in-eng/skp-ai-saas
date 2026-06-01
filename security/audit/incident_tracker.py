class IncidentTracker:
    async def create_incident(self, title: str):
        return {
            "incident": title,
            "status": "open"
        }

incident_tracker = IncidentTracker()