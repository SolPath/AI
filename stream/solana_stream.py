import asyncio, random, time
from typing import AsyncIterator, NamedTuple, Optional
from utils.logger import get_logger
from utils.config import cfg
from utils.rpc import RPC

log = get_logger("stream")

class NewTokenEvent(NamedTuple):
    mint: str
    symbol: str
    name: str
    ts: float

class SolanaStream:
    """Research-mode watcher emitting simulated 'new token' events.
    Replace with Pump.fun feed or on-chain program logs in production.
    Also exposes an RPC client for metrics collection."""
    def __init__(self, rpc_url: Optional[str] = None):
        self.rpc = RPC(rpc_url or cfg.rpc_url)

    async def watch_new_tokens(self) -> AsyncIterator[NewTokenEvent]:
        symbols = ["MOO","FROG","BARA","LLAMA","YUMI"]
        while True:
            await asyncio.sleep(random.uniform(1.5, 3.5))
            mint = "SoL" + hex(random.randrange(10**10, 10**11))[2:]
            s = random.choice(symbols)
            yield NewTokenEvent(mint=mint, symbol=s, name=f"{s} Token", ts=time.time())
