from dataclasses import dataclass

@dataclass
class RiskTag:
    tag: str
    reason: str

def risk_labels(snapshot: dict) -> list[RiskTag]:
    tags: list[RiskTag] = []
    if snapshot["top10_share"] > 0.85:
        tags.append(RiskTag(tag="concentration", reason=">85% in top10"))
    if snapshot["holders"] < 30:
        tags.append(RiskTag(tag="illiquid", reason="too few holders"))
    return tags
