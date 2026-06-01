class ServerMonitor:
    async def monitor(self):
        return {
            "server": "online"
        }

server_monitor = ServerMonitor()