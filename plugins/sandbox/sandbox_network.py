class SandboxNetwork:
    async def configure_network(self):
        return {
            "network_mode": "restricted",
            "status": "configured"
        }


sandbox_network = SandboxNetwork()