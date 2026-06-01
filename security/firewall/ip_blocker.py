class IPBlocker:
    async def block_ip(self, ip_address: str):
        return {
            "ip": ip_address,
            "status": "blocked"
        }

    async def unblock_ip(self, ip_address: str):
        return {
            "ip": ip_address,
            "status": "unblocked"
        }

ip_blocker = IPBlocker()