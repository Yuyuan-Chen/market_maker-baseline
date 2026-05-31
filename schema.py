from dataclasses import dataclass, asdict
from enum import Enum
from typing import Optional, Dict, Any


class OrderState(str, Enum):
    DECISION = "decision"
    SUBMIT = "submit"
    ACTIVE = "active"
    CANCEL = "cancel"
    FILL = "fill"
    EXPIRE = "expire"


@dataclass
class OrderLifecycleEvent:
    quote_id: int
    side: str
    state: OrderState
    ts: int
    price: float
    size: float
    reason: str = ""
    queue_ahead: float = 0.0
    fill_ts: Optional[int] = None
    fill_reason: Optional[str] = None
    parent_quote_id: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["state"] = self.state.value
        return d


@dataclass
class Quote:
    quote_id: int
    side: str
    decision_ts: int
    quote_price: float
    size: float
    queue_ahead: float
    latency_ms: int = 100
    expiry_ms: int = 5000

    @property
    def submit_ts(self) -> int:
        return self.decision_ts

    @property
    def active_ts(self) -> int:
        return self.decision_ts + self.latency_ms * 1_000_000

    @property
    def expiry_ts(self) -> int:
        return self.active_ts + self.expiry_ms * 1_000_000


@dataclass
class SimulationResult:
    quote_id: int
    side: str
    decision_ts: int
    submit_ts: int
    active_ts: int
    expiry_ts: int
    quote_price: float
    size: float
    queue_ahead: float
    final_state: str
    fill_ts: int
    fill_reason: str
    explanation: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
