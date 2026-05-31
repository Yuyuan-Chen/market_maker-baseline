from pathlib import Path
from typing import List

import pandas as pd

from .io import load_config, read_table, normalize_timestamp_ns
from .schema import Quote
from .simulator import simulate_orders


def build_top_of_book_quotes(
    book: pd.DataFrame,
    quote_size: float,
    latency_ms: int,
    expiry_ms: int,
    timestamp_col: str = "timestamp",
    max_rows: int = 10000,
) -> List[Quote]:
    required = {"bid_p1", "ask_p1", "bid_q1", "ask_q1", timestamp_col}
    missing = required - set(book.columns)
    if missing:
        raise KeyError(f"Book missing required columns: {sorted(missing)}")

    quotes: List[Quote] = []
    rows = book.head(max_rows).reset_index(drop=True)

    quote_id = 1
    for _, row in rows.iterrows():
        ts = int(row[timestamp_col])
        quotes.append(Quote(
            quote_id=quote_id,
            side="bid",
            decision_ts=ts,
            quote_price=float(row["bid_p1"]),
            size=float(quote_size),
            queue_ahead=float(row["bid_q1"]),
            latency_ms=int(latency_ms),
            expiry_ms=int(expiry_ms),
        ))
        quote_id += 1

        quotes.append(Quote(
            quote_id=quote_id,
            side="ask",
            decision_ts=ts,
            quote_price=float(row["ask_p1"]),
            size=float(quote_size),
            queue_ahead=float(row["ask_q1"]),
            latency_ms=int(latency_ms),
            expiry_ms=int(expiry_ms),
        ))
        quote_id += 1

    return quotes


def run_baseline(config_path: str) -> pd.DataFrame:
    cfg = load_config(config_path)

    timestamp_col = cfg["data"].get("timestamp_col", "timestamp")
    quote_size = cfg["baseline"].get("quote_size", 1.0)
    latency_ms = cfg["baseline"].get("latency_ms", 100)
    expiry_ms = cfg["baseline"].get("expiry_ms", 5000)
    tick_size = cfg["baseline"].get("tick_size", 0.1)
    max_rows = cfg["baseline"].get("max_rows", 10000)

    book = normalize_timestamp_ns(
        read_table(cfg["data"]["orderbook_path"]),
        col=timestamp_col,
    )
    trades = normalize_timestamp_ns(
        read_table(cfg["data"]["trades_path"]),
        col=timestamp_col,
    )

    quotes = build_top_of_book_quotes(
        book=book,
        quote_size=quote_size,
        latency_ms=latency_ms,
        expiry_ms=expiry_ms,
        timestamp_col=timestamp_col,
        max_rows=max_rows,
    )

    result = simulate_orders(
        quotes,
        book=book,
        trades=trades,
        timestamp_col=timestamp_col,
        tick_size=tick_size,
    )

    output_path = Path(cfg["output"]["orders_path"])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output_path, index=False)

    return result
