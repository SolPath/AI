from dataclasses import asdict
from .alpha_detector import detect_alpha
from .risk_filter import risk_labels

def build_report(fusion: dict) -> dict:
    snap = fusion["drivers"]["snapshot"] if "drivers" in fusion else fusion["snapshot"]
    alpha = [asdict(a) for a in detect_alpha({**fusion, "snapshot": snap, "solpath_score": fusion.get("solpath_score", fusion.get("score", 0))})]
    risks = [asdict(r) for r in risk_labels(snap)]
    return {"solpath_score": fusion.get("solpath_score", fusion.get("score", 0)), "snapshot": snap, "alpha": alpha, "risk": risks}
