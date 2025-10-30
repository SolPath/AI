from fastapi import FastAPI, Query
from pydantic import BaseModel
from utils.config import cfg
from core.analyzer import Analyzer
from signals.report_builder import build_report

app = FastAPI(title="SolPath (道途)", version="0.1.0")
az = Analyzer()

class Health(BaseModel):
    name: str
    version: str
    rpc: str

@app.get("/health", response_model=Health)
async def health():
    return Health(name="solpath", version="0.1.0", rpc=cfg.rpc_url)

@app.get("/tokens/snapshot")
async def token_snapshot(mint:str, symbol:str="TKN", name:str="Token", window:str=Query("24h")):
    fusion = await az.solpath_score(mint, symbol, name)
    return build_report({"score": fusion.score, "drivers": fusion.drivers})

@app.get("/insights/top")
async def insights_top(limit:int=20):
    return [{"mint": f"Mint{i}", "solpath_score": 0.9 - i*0.01} for i in range(min(limit, 20))]
