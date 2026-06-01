class DocumentLoader:
    async def load_document(self, path: str):
        return {
            "document": path,
            "status": "loaded"
        }


document_loader = DocumentLoader()