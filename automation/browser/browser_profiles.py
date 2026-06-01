class BrowserProfiles:
    async def load_profile(self, profile_name: str):
        return {"profile": profile_name, "loaded": True}

browser_profiles = BrowserProfiles()