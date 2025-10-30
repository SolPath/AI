from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any
import numpy as np
from utils.rpc import RPC
from utils.logger import get_logger

log = get_logger("metrics")

@dataclass
class Snapshot:
    holders: int
    top10_share: float
    tx_1h: int
    tx_24h: int
    velocity: float

class TokenMetrics:
    def __init__(self, rpc: RPC):
        self.rpc = rpc

    async def _holders(self, mint: str) -> Dict[str, Any]:
        data = await self.rpc.get_token_accounts(mint)
        accounts = data.get("value", [])
        holders = len(accounts)
        # Fake amounts may be missing in research mode, guard with defaults
        def amt(x): 
            v = x.get("amount") or {}
            return v.get("uiAmount") or 0
        top10 = sum(amt(a) for a in accounts[:10]) or 1
        total = sum(amt(a) for a in accounts) or 1
        return {"holders": holders, "top10_share": min(top10/total, 1.0)}

    async def _tx(self, address: str, limit: int = 200) -> Dict[str, int]:
        data = await self.rpc.get_signatures(address, limit=limit)
        n = len(data) if isinstance(data, list) else 0
        return {"tx_1h": max(int(n*0.2), 0), "tx_24h": n}

    async def compute_snapshot(self, mint: str) -> Snapshot:
        holders = await self._holders(mint)
        tx = await self._tx(mint)
        vel = (tx["tx_1h"] + 1) / (holders["holders"] + 5)
        return Snapshot(
            holders=holders["holders"],
            top10_share=holders["top10_share"],
            tx_1h=tx["tx_1h"],
            tx_24h=tx["tx_24h"],
            velocity=float(np.tanh(vel))
        )
