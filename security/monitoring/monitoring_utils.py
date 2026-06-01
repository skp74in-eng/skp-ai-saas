class MonitoringUtils:
    async def health_check(self):
        return {
            "monitoring": "healthy"
        }

monitoring_utils = MonitoringUtils()