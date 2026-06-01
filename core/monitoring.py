import psutil


class SystemMonitor:
    def stats(self):
        return {
            "cpu": psutil.cpu_percent(),
            "memory": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage('/').percent
        }


monitor = SystemMonitor()