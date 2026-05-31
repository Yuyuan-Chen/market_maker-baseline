from typing import List

import numpy as np
import pandas as pd

from .schema import Quote, SimulationResult


def _opposing_trade_side(side: str) -> str:
    if side == "bid":
        return "sell"
    if side == "ask":
        return "buy"
    raise ValueError(f"side must be bid or ask, got {side}")


def _through_condition(side: str, quote_price: float, future_book: pd.DataFrame) -> pd.Series:
    if side == "bid":
        if "bid_p1" not in future_book.columns:
            return pd.Series(False, index=future_book.index)
        return future_book["bid_p1"] < quote_price
    if side == "ask":
        if "ask_p1" not in future_book.columns:
            return pd.Series(False, index=future_book.index)
        return future_book["ask_p1"] > quote_price
    raise ValueError(side)


def _queue_fill_ts(
    quote: Quote,
    trades: pd.DataFrame,
    timestamp_col: str,
    price_col: str,
    side_col: str,
    qty_col: str,
    tick_size: float,
) -> int:
    if trades.empty:
        return -1

    opp_side = _opposing_trade_side(quote.side)
    window = trades[
        (trades[timestamp_col] >= quote.active_ts)
        & (trades[timestamp_col] <= quote.expiry_ts)
        & (trades[side_col].astype(str).str.lower() == opp_side)
    ].copy()

    if window.empty:
        return -1

    # Conservative queue model:
    # only trades exactly at our quote price count toward queue depletion.
    same_price = np.isclose(
        window[price_col].astype(float),
        float(quote.quote_price),
        atol=tick_size / 2,
    )
    window = window[same_price].copy()

    if window.empty:
        return -1

    window["cum_qty"] = window[qty_col].astype(float).cumsum()
    threshold = float(quote.queue_ahead) + float(quote.size)
    hit = window[window["cum_qty"] >= threshold]

    if hit.empty:
        return -1

    return int(hit.iloc[0][timestamp_col])


def simulate_order(
    quote: Quote,
    book: pd.DataFrame,
    trades: pd.DataFrame,
    timestamp_col: str = "timestamp",
    price_col: str = "price",
    side_col: str = "side",
    qty_col: str = "quantity",
    tick_size: float = 0.1,
) -> SimulationResult:
    future_book = book[
        (book[timestamp_col] >= quote.active_ts)
        & (book[timestamp_col] <= quote.expiry_ts)
    ]

    through_ts = -1
    if not future_book.empty:
        through_mask = _through_condition(quote.side, quote.quote_price, future_book)
        through_rows = future_book[through_mask]
        if not through_rows.empty:
            through_ts = int(through_rows.iloc[0][timestamp_col])

    queue_ts = _queue_fill_ts(
        quote=quote,
        trades=trades,
        timestamp_col=timestamp_col,
        price_col=price_col,
        side_col=side_col,
        qty_col=qty_col,
        tick_size=tick_size,
    )

    fill_candidates = []
    if through_ts >= 0:
        fill_candidates.append(("Through", through_ts))
    if queue_ts >= 0:
        fill_candidates.append(("Queue", queue_ts))

    if fill_candidates:
        fill_reason, fill_ts = sorted(fill_candidates, key=lambda x: x[1])[0]
        final_state = "fill"
        explanation = (
            f"Filled by {fill_reason}: order became active at {quote.active_ts}, "
            f"filled at {fill_ts}, before expiry {quote.expiry_ts}."
        )
    else:
        fill_ts = -1
        fill_reason = "Expired"
        final_state = "expire"
        explanation = (
            f"Not filled: no price-through or queue exhaustion between "
            f"active_ts={quote.active_ts} and expiry_ts={quote.expiry_ts}."
        )

    return SimulationResult(
        quote_id=quote.quote_id,
        side=quote.side,
        decision_ts=quote.decision_ts,
        submit_ts=quote.submit_ts,
        active_ts=quote.active_ts,
        expiry_ts=quote.expiry_ts,
        quote_price=quote.quote_price,
        size=quote.size,
        queue_ahead=quote.queue_ahead,
        final_state=final_state,
        fill_ts=fill_ts,
        fill_reason=fill_reason,
        explanation=explanation,
    )


def simulate_orders(
    quotes: List[Quote],
    book: pd.DataFrame,
    trades: pd.DataFrame,
    **kwargs,
) -> pd.DataFrame:
    return pd.DataFrame([
        simulate_order(q, book=book, trades=trades, **kwargs).to_dict()
        for q in quotes
    ])
