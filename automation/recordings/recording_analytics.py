class RecordingAnalytics:
    async def generate_stats(self):
        return {
            "total_recordings": 0,
            "successful_replays": 0
        }

recording_analytics = RecordingAnalytics()