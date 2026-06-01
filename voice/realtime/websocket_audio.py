class WebSocketAudio:
    async def connect(self):
        return {
            "connection": "websocket_audio",
            "status": "connected"
        }


websocket_audio = WebSocketAudio()