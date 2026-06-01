class ContextBuilder:
    async def build_context(self, documents: list):
        return {
            "documents": len(documents),
            "context": "Generated contextual information"
        }


context_builder = ContextBuilder()