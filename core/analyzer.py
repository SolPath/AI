from dataclasses import asdict, dataclass
from typing import Dict, Any
from utils.logger import get_logger
from utils.config import cfg
from utils.rpc import RPC
from .metrics import TokenMetrics
from .sentiment import SocialSentiment

log = get_logger("analyzer")

@dataclass
class Fusion:
    score: float
    drivers: Dict[str, Any]

class Analyzer:
    def __init__(self, rpc_url:str|None=None):
        self.rpc = RPC(rpc_url or cfg.rpc_url)
        self.metrics = TokenMetrics(self.rpc)
        self.sentiment = SocialSentiment()

    async def solpath_score(self, mint:str, symbol:str, name:str)->Fusion:
        snap = await self.metrics.compute_snapshot(mint)
        s = await self.sentiment.score_async(symbol, name)
        x = (
            0.35 * (snap.velocity)
            + 0.25 * (1 - snap.top10_share)
            + 0.25 * (s.buzz)
            + 0.15 * ((s.polarity + 1)/2)
        )
        # logistic fusion
        import math
        score = 1 / (1 + math.exp(-4*(x-0.5)))
        return Fusion(score=float(score), drivers={
            "snapshot": asdict(snap),
            "sentiment": {"polarity": s.polarity, "buzz": s.buzz}
        })
