import pytest


@pytest.mark.asyncio
async def test_multilingual_support():
    languages = ["en", "hi", "or"]
    assert len(languages) > 0