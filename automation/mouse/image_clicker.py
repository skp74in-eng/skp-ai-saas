class ImageClicker:
    async def validate_image(self, image_name: str):
        return {
            "image": image_name,
            "status": "validated"
        }

image_clicker = ImageClicker()