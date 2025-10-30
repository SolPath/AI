import asyncio
from stream.solana_stream import SolanaStream
from .analyzer import Analyzer
from utils.logger import get_logger

log = get_logger("watcher")

async def main():
    stream = SolanaStream()
    az = Analyzer()
    async for evt in stream.watch_new_tokens():
        f = await az.solpath_score(evt.mint, evt.symbol, evt.name)
        if f.score > 0.78:
            log.info("ALPHA %s (%.2f) %s", evt.symbol, f.score, f.drivers)

if __name__ == "__main__":
    asyncio.run(main())
