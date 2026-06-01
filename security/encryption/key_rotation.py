class KeyRotation:
    async def rotate(self, key_name: str):
        return {
            "key": key_name,
            "status": "rotated"
        }

key_rotation = KeyRotation()