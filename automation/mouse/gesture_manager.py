class GestureManager:
    async def register_gesture(self, name: str):
        return {
            "gesture": name,
            "status": "registered"
        }

gesture_manager = GestureManager()