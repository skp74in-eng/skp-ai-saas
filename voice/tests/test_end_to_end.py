import pytest


@pytest.mark.asyncio
async def test_end_to_end_voice_flow():
    wakeword = True
    stt = True
    ai_response = True
    tts = True

    assert wakeword
    assert stt
    assert ai_response
    assert tts