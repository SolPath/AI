import aiohttp
from typing import Dict, Any
from utils.logger import get_logger
from utils.config import cfg

log = get_logger("sync")

class SyncManager:
    """Fetch external metadata (Dexscreener / Pump.fun) for enrichment."""
    def __init__(self):
        self._timeout = aiohttp.ClientTimeout(total=15)

    async def fetch_dex_pair(self, mint: str) -> Dict[str, Any]:
        url = f"{cfg.dex_api}/tokens/v1/solana/{mint}"
        async with aiohttp.ClientSession(timeout=self._timeout) as s:
            async with s.get(url) as r:
                if r.status != 200:
                    return {"ok": False, "status": r.status}
                return await r.json()
