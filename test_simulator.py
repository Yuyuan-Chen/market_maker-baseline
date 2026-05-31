import pandas as pd

from mm_baseline.schema import Quote
from mm_baseline.simulator import simulate_order


def test_bid_fills_by_through():
    book = pd.DataFrame({
        "timestamp": [0, 100_000_000, 200_000_000],
        "bid_p1": [100.0, 99.9, 99.8],
        "ask_p1": [100.1, 100.0, 99.9],
    })
    trades = pd.DataFrame({
        "timestamp": [],
        "side": [],
        "price": [],
        "quantity": [],
    })
    q = Quote(
        quote_id=1,
        side="bid",
        decision_ts=0,
        quote_price=100.0,
        size=1.0,
        queue_ahead=1.0,
        latency_ms=100,
        expiry_ms=5000,
    )
    res = simulate_order(q, book, trades)
    assert res.final_state == "fill"
    assert res.fill_reason == "Through"


def test_ask_fills_by_queue():
    book = pd.DataFrame({
        "timestamp": [0, 100_000_000, 200_000_000],
        "bid_p1": [99.9, 99.9, 99.9],
        "ask_p1": [100.0, 100.0, 100.0],
    })
    trades = pd.DataFrame({
        "timestamp": [150_000_000, 180_000_000],
        "side": ["buy", "buy"],
        "price": [100.0, 100.0],
        "quantity": [0.5, 2.0],
    })
    q = Quote(
        quote_id=2,
        side="ask",
        decision_ts=0,
        quote_price=100.0,
        size=1.0,
        queue_ahead=1.0,
        latency_ms=100,
        expiry_ms=5000,
    )
    res = simulate_order(q, book, trades)
    assert res.final_state == "fill"
    assert res.fill_reason == "Queue"


def test_order_expires_without_fill():
    book = pd.DataFrame({
        "timestamp": [0, 100_000_000, 200_000_000],
        "bid_p1": [100.0, 100.0, 100.0],
        "ask_p1": [100.1, 100.1, 100.1],
    })
    trades = pd.DataFrame({
        "timestamp": [150_000_000],
        "side": ["buy"],
        "price": [100.1],
        "quantity": [0.1],
    })
    q = Quote(
        quote_id=3,
        side="bid",
        decision_ts=0,
        quote_price=100.0,
        size=1.0,
        queue_ahead=10.0,
        latency_ms=100,
        expiry_ms=5000,
    )
    res = simulate_order(q, book, trades)
    assert res.final_state == "expire"
    assert res.fill_reason == "Expired"
