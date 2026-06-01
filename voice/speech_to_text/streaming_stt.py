class StreamingSTT:
    async def start_stream(self):
        return {
            "stream": "active",
            "status": "transcribing"
        }


streaming_stt = StreamingSTT()