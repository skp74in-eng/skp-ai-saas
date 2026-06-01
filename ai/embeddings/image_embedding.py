class ImageEmbedding:
    async def generate_image_embedding(self, image_path: str):
        return {
            "image": image_path,
            "embedding": [0.9, 0.7, 0.4]
        }


image_embedding = ImageEmbedding()