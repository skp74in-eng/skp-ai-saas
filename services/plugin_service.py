import importlib


class PluginService:

    @staticmethod
    def load_plugin(plugin_name: str):

        module = importlib.import_module(
            f"plugins.{plugin_name}"
        )

        return module