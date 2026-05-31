import pandas as pd

from mm_baseline.audit import explain_order_row


def test_explain_filled_order():
    row = pd.Series({
        "quote_id": 1,
        "final_state": "fill",
        "fill_reason": "Through",
        "active_ts": 100,
        "fill_ts": 200,
        "expiry_ts": 500,
        "quote_price": 100.0,
    })
    text = explain_order_row(row)
    assert "filled" in text
    assert "Through" in text


def test_explain_expired_order():
    row = pd.Series({
        "quote_id": 2,
        "final_state": "expire",
        "fill_reason": "Expired",
        "active_ts": 100,
        "fill_ts": -1,
        "expiry_ts": 500,
        "quote_price": 100.0,
    })
    text = explain_order_row(row)
    assert "not filled" in text
    assert "Expired" in text
