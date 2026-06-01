class AuthMiddleware:
    async def process(self):
        return {
            "middleware": "processed"
        }

auth_middleware = AuthMiddleware()