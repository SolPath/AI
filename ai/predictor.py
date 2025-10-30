from dataclasses import dataclass

@dataclass
class OnlinePredictor:
    seed: int = 42

    def fuse(self, metrics, sentiment) -> float:
        v = getattr(metrics, "velocity", metrics.get("velocity", 0.0))
        t10 = getattr(metrics, "top10_share", metrics.get("top10_share", 0.0))
        pol = sentiment.get("polarity") if isinstance(sentiment, dict) else getattr(sentiment, "polarity", 0.0)
        buzz = sentiment.get("buzz") if isinstance(sentiment, dict) else getattr(sentiment, "buzz", 0.0)
        x = 0.4*v + 0.25*(1-t10) + 0.2*buzz + 0.15*((pol+1)/2)
        import math
        return float(1/(1+math.exp(-5*(x-0.5))))
