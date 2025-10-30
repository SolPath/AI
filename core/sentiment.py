import re, math
from dataclasses import dataclass
from typing import List
from utils.logger import get_logger

log = get_logger("sentiment")

POS = {"moon","pump","bull","goat","alpha","fire","send","gem","rocket","letsgo"}
NEG = {"rug","scam","dump","exit","rekt","dead","bag","paper","warn"}

@dataclass
class SentimentScore:
    polarity: float  # [-1..1]
    buzz: float      # [0..1]

class SocialSentiment:
    """Lightweight lexicon + heuristics (replace with LLM in production)."""
    def normalize(self, text:str):
        return re.findall(r"[a-zA-Z]+", text.lower())

    def score(self, texts: List[str]) -> SentimentScore:
        if not texts:
            return SentimentScore(0.0, 0.0)
        pos=neg=0; tokens=0
        for t in texts[:200]:
            toks = self.normalize(t)
            tokens += len(toks)
            pos += sum(1 for w in toks if w in POS)
            neg += sum(1 for w in toks if w in NEG)
        pol = (pos - neg) / max(pos + neg + 2, 2)
        buzz = min(math.log10(2 + tokens/80), 1.0)
        return SentimentScore(float(pol), float(buzz))

    async def score_async(self, symbol:str, name:str)->SentimentScore:
        fake = [f"{symbol} to the moon", f"{name} is not a rug", "alpha call"]
        return self.score(fake)
