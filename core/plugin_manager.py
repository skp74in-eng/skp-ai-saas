import os


class PluginManager:
    def __init__(self, plugin_dir="backend/plugins/installed"):
        self.plugin_dir = plugin_dir

    def list_plugins(self):
        return os.listdir(self.plugin_dir)


plugin_manager = PluginManager()