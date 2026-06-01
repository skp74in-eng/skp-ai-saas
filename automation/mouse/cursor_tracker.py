class CursorTracker:
    async def get_position(self):
        return {
            "x": 0,
            "y": 0
        }

cursor_tracker = CursorTracker()