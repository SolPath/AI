import asyncio
from core.analyzer import Analyzer

async def _run():
    az = Analyzer()
    f = await az.solpath_score("SoLdeadbeef", "TEST", "Test Token")
    assert 0.0 <= f.score <= 1.0
    assert "snapshot" in f.drivers and "sentiment" in f.drivers

def test_solpath_score():
    asyncio.run(_run())
