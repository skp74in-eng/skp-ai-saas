class VoiceProfiles:
    async def list_profiles(self):
        return {
            "profiles": [
                "male_voice",
                "female_voice",
                "robotic_voice",
                "assistant_voice"
            ]
        }


voice_profiles = VoiceProfiles()