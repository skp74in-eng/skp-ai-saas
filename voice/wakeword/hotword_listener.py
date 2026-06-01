class HotwordListener:
    async def listen(self):
        return {
            "listener": "active",
            "status": "waiting_for_hotword"
        }


hotword_listener = HotwordListener()