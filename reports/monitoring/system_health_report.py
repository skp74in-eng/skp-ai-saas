from datetime import datetime
from typing import Dict, Any
import psutil


class SystemHealthReport:
    """
    Enterprise System Health Report Engine
    """

    @staticmethod
    def generate() -> Dict[str, Any]:
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "cpu": {
                "usage_percent": psutil.cpu_percent(interval=1),
                "cores": psutil.cpu_count(logical=True),
            },
            "memory": {
                "total": psutil.virtual_memory().total,
                "used": psutil.virtual_memory().used,
                "percent": psutil.virtual_memory().percent,
            },
            "disk": {
                "total": psutil.disk_usage("/").total,
                "used": psutil.disk_usage("/").used,
                "percent": psutil.disk_usage("/").percent,
            },
            "network": {
                "bytes_sent": psutil.net_io_counters().bytes_sent,
                "bytes_received": psutil.net_io_counters().bytes_recv,
            },
            "status": "healthy",
        }

    @staticmethod
    def health_score() -> float:
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent

        score = 100 - ((cpu + ram) / 2)
        return round(max(score, 0), 2)