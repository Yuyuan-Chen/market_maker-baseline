import pandas as pd


def explain_order_row(row: pd.Series) -> str:
    final_state = str(row.get("final_state", "")).lower()
    fill_reason = str(row.get("fill_reason", ""))
    quote_id = row.get("quote_id", "")

    if final_state == "fill":
        return (
            f"quote_id={quote_id} filled. "
            f"Reason={fill_reason}. "
            f"active_ts={row.get('active_ts')} fill_ts={row.get('fill_ts')} "
            f"expiry_ts={row.get('expiry_ts')} price={row.get('quote_price')}."
        )

    if final_state == "expire":
        return (
            f"quote_id={quote_id} not filled. "
            f"Reason=Expired. No conservative price-through or queue exhaustion "
            f"was observed between active_ts={row.get('active_ts')} "
            f"and expiry_ts={row.get('expiry_ts')}."
        )

    return f"quote_id={quote_id} has state={final_state}; row={row.to_dict()}"


def add_explanations(orders: pd.DataFrame) -> pd.DataFrame:
    out = orders.copy()
    out["order_explanation"] = out.apply(explain_order_row, axis=1)
    return out


def explain_by_quote_id(path: str, quote_id: int) -> str:
    df = pd.read_csv(path)
    hit = df[df["quote_id"] == quote_id]
    if hit.empty:
        raise KeyError(f"quote_id not found: {quote_id}")
    return explain_order_row(hit.iloc[0])
