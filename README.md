# 🌊 SolPath (道途) — AI Analyst for Solana Tokens

> “Balance through transparency. Code through clarity.”  
> 道途 — *the path between noise and signal on Solana.*

SolPath is a **research framework** that analyzes **on‑chain activity** (holders, liquidity, tx flow) together with **social signals** (Twitter/X, Telegram) to surface **early patterns** around meme coins and emerging tokens on **Solana**.

- 🧠 AI modules to detect anomalies, crowd shifts, and attention spikes  
- 🔍 Real‑time watchers for new tokens and liquidity changes  
- 📡 Social listening with language‑model scoring  
- 🧪 Clear APIs and a minimal dashboard for exploration

---

## ⚙️ Architecture

```
                ┌──────────────────────────────┐
                │         DASH (Web)           │
                │  Static HTML + REST fetch    │
                └──────────────┬───────────────┘
                               │
                               ▼
                ┌──────────────────────────────┐
                │         API (FastAPI)        │
                │ /tokens  /insights  /metrics │
                └──────────────┬───────────────┘
                               │
                               ▼
        ┌────────────────────────────────────────────────┐
        │                CORE PIPELINE                    │
        │ stream/solana_stream.py  →  core/analyzer.py   │
        │              ↘ utils/rpc.py   ↙                │
        └────────────────────────────────────────────────┘
                 │                 │                 │
                 ▼                 ▼                 ▼
           ai/predictor.py   signals/alpha_*   core/sentiment.py
```

### Key Ideas
- **On‑chain first.** Social context is a *modifier*, not a replacement.  
- **Explain before predict.** Metrics and traces come with reasoning.  
- **Reproducible.** Deterministic seeds, concise configs, testable components.

---

## 🧩 Modules

| Folder | Purpose |
|---|---|
| `core/` | Token analyzer, metrics, sentiment fusion |
| `ai/` | Embeddings, training, online predictor |
| `stream/` | Live Solana events (RPC/WebSocket), routing |
| `signals/` | Alpha patterns, risk filters, report builder |
| `api/` | FastAPI server exposing tokens, insights, metrics |
| `dash/` | Simple dashboard driven by the API |
| `utils/` | Config, logging, RPC helpers |
| `tests/` | Unit tests for core logic, API, and models |

---

## 🚀 Quickstart (research mode)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# launch API
uvicorn api.server:app --reload --port 8808
# open dash/index.html in a browser (uses the API)
```

Minimal `.env` (optional):

```
SOLANA_RPC=https://api.mainnet-beta.solana.com
PUMPFUN_API=https://frontend-api-v3.pump.fun
DEX_API=https://api.dexscreener.com
```

---

## 🔬 Example: Token snapshot via API

```bash
curl -s "http://localhost:8808/tokens/snapshot?mint=<MINT>&window=24h" | jq .
```

Returns metrics (holders, tx count, velocity), sentiment scores, and fused **SolPath Score** ∈ [0,1].

---

## 🧠 Pseudo-code (core analyzer)

```python
from stream.solana_stream import SolanaStream
from core.metrics import TokenMetrics
from core.sentiment import SocialSentiment
from ai.predictor import OnlinePredictor

stream = SolanaStream(rpc_url=cfg.rpc)
metrics = TokenMetrics(rpc=stream.rpc)
sent = SocialSentiment()
clf = OnlinePredictor(seed=42)

async for event in stream.watch_new_tokens():
    m = await metrics.compute_snapshot(event.mint)
    s = await sent.score_async(event.symbol, event.name)
    score = clf.fuse(m, {"polarity": s.polarity, "buzz": s.buzz})  # -> SolPath Score
    if score > 0.78:
        publish_alpha(event.mint, score, m.__dict__, s.__dict__)
```

---

## 🛠 API (FastAPI)

- `GET /health` → status & versions  
- `GET /tokens/snapshot?mint=...&window=24h` → current metrics  
- `GET /insights/top?limit=20` → top tokens by **SolPath Score**  
- `GET /metrics/holders?mint=...` → holder curve (time series)

---

## 🧪 Tests

- Metric stability (rolling windows)  
- Predictor determinism (seeded)  
- API contract (status codes, JSON schema)

---

## 🧘 Philosophy

> “We don’t chase pumps. We study **path formation**.”  
> “Attention is a wave. Liquidity is the shore.”  
> “Balance through transparency.”

---

> **Disclaimer:**  
> SOLPATH is a research and educational project.  
> It does not involve financial transactions, investments, or token issuance.
