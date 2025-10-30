import aiohttp
from typing import Any, Dict, Optional
from .logger import get_logger

log = get_logger("rpc")

class RPC:
    def __init__(self, url: str):
        self.url = url
        self._session: Optional[aiohttp.ClientSession] = None

    async def _ensure(self):
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=20))

    async def _post(self, method: str, params: list[Any] | None = None) -> Dict[str, Any]:
        await self._ensure()
        payload = {"jsonrpc":"2.0","id":1,"method":method,"params":params or []}
        async with self._session.post(self.url, json=payload) as r:
            r.raise_for_status()
            data = await r.json()
            if "error" in data:
                raise RuntimeError(f"RPC error: {data['error']}")
            return data.get("result", {})

    async def get_token_accounts(self, mint: str) -> Dict[str, Any]:
        return await self._post("getTokenLargestAccounts", [mint])

    async def get_signatures(self, address: str, limit:int=50) -> Dict[str, Any]:
        return await self._post("getSignaturesForAddress", [address, {"limit": limit}])

    async def close(self):
        if self._session:
            await self._session.close()
