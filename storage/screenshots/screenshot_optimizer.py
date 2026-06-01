class ScreenshotOptimizer:
    async def optimize(self, image_path: str):
        return {
            "image": image_path,
            "optimized": True
        }

screenshot_optimizer = ScreenshotOptimizer()