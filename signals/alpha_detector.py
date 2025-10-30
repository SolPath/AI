from dataclasses import dataclass, asdict
from typing import Dict, Any, List

@dataclass
class AlphaSignal:
    kind: str
    score: float
    reason: str

def detect_alpha(fusion: Dict[str, Any]) -> List[AlphaSignal]:
    s = fusion["solpath_score"] if "solpath_score" in fusion else fusion["score"]
    snap = fusion["snapshot"] if "snapshot" in fusion else fusion["drivers"]["snapshot"]
    res: List[AlphaSignal] = []
    if s > 0.82 and snap["velocity"] > 0.6 and snap["top10_share"] < 0.45:
        res.append(AlphaSignal(kind="early_growth", score=s, reason="velocity↑, holders diversified"))
    if snap["tx_1h"] > 30 and snap["holders"] > 120:
        res.append(AlphaSignal(kind="attention_spike", score=min(0.9, s+0.05), reason="tx surge + base of holders"))
    return res
