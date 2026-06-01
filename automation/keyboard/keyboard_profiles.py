class KeyboardProfiles:
    async def load_profile(self, profile: str):
        return {
            "profile": profile,
            "status": "loaded"
        }

keyboard_profiles = KeyboardProfiles()