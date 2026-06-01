class VectorSecurity:
    async def validate_access(self, user: str):
        return {
            "user": user,
            "authorized": True
        }


vector_security = VectorSecurity()