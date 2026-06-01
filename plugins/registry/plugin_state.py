class PluginState:
    def __init__(self):
        self.states = {}

    async def update_state(self, plugin: str, state: str):
        self.states[plugin] = state

        return {
            "plugin": plugin,
            "state": state
        }


plugin_state = PluginState()