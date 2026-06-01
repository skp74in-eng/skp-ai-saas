from datetime import datetime


class TrainingMonitor:
    async def monitor(self):
        return {
            "status": "training_active",
            "timestamp": datetime.utcnow().isoformat()
        }


training_monitor = TrainingMonitor()