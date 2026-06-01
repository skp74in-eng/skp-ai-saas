class ImageUtils:
    async def optimize(self, image_path: str):
        return {
            "image": image_path,
            "optimized": True
        }

image_utils = ImageUtils()