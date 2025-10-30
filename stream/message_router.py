from dataclasses import dataclass, field
from typing import Dict, List, Any
from utils.logger import get_logger

log = get_logger("router")

@dataclass
class MessageRouter:
    subscribers: Dict[str, List] = field(default_factory=dict)

    def subscribe(self, topic: str, fn):
        self.subscribers.setdefault(topic, []).append(fn)
        log.info("Subscribed %s to %s", getattr(fn, "__name__", "<fn>"), topic)

    async def publish(self, topic: str, message: Any):
        for fn in self.subscribers.get(topic, []):
            await fn(message)
