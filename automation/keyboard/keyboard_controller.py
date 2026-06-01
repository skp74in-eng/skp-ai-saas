class KeyboardController:
    async def initialize(self):
        return {"service": "keyboard", "status": "ready"}

keyboard_controller = KeyboardController()