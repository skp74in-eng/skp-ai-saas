class DependencyLoader:
    async def load_dependencies(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "dependencies": [],
            "status": "dependencies_loaded"
        }


dependency_loader = DependencyLoader()