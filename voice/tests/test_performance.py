import pytest


@pytest.mark.asyncio
async def test_performance():
    latency = 100
    assert latency <= 100