from __future__ import annotations
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    rpc_url: str = os.getenv("SOLANA_RPC", "https://api.mainnet-beta.solana.com")
    pump_api: str = os.getenv("PUMPFUN_API", "https://frontend-api-v3.pump.fun")
    dex_api: str = os.getenv("DEX_API", "https://api.dexscreener.com")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

cfg = Config()
