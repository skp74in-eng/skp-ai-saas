class Chunking:
    async def split_text(self, text: str, size: int = 500):
        chunks = [text[i:i + size] for i in range(0, len(text), size)]

        return {
            "chunks": chunks,
            "total_chunks": len(chunks)
        }


chunking = Chunking()