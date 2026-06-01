class MouseController:
    async def initialize(self):
        return {
            "service": "mouse",
            "status": "ready"
        }

mouse_controller = MouseController()