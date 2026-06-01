class KeyboardListener:
    async def start(self):
        return {
            "listener": "started"
        }

    async def stop(self):
        return {
            "listener": "stopped"
        }

keyboard_listener = KeyboardListener()