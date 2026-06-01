class ActivationHandler:
    async def activate(self):
        return {
            "assistant": "activated",
            "status": "running"
        }


activation_handler = ActivationHandler()