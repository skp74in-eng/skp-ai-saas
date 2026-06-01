class MouseProfiles:
    async def load_profile(self, profile: str):
        return {
            "profile": profile,
            "status": "loaded"
        }

mouse_profiles = MouseProfiles()