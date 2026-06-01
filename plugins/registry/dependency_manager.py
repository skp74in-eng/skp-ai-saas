class DependencyManager:
    def __init__(self):
        self.dependencies = {}

    async def add_dependency(self, plugin: str, dependency: str):
        self.dependencies.setdefault(plugin, []).append(dependency)

        return {
            "plugin": plugin,
            "dependency": dependency,
            "status": "added"
        }


dependency_manager = DependencyManager()