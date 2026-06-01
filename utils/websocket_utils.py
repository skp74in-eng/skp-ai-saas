class WebSocketUtils:
    async def status(self):
        return {
            "websocket": "connected"
        }

websocket_utils = WebSocketUtils()