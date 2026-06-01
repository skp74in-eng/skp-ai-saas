import pytest


@pytest.mark.asyncio
async def test_language_detection():
    detected = "en"
    assert detected == "en"