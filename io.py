from pathlib import Path
from typing import Any, Dict

import pandas as pd
import yaml


def load_config(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def read_table(path: str) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(p)
    if p.suffix.lower() == ".parquet":
        return pd.read_parquet(p)
    if p.suffix.lower() in [".csv", ".txt"]:
        return pd.read_csv(p)
    raise ValueError(f"Unsupported file type: {p.suffix}")


def normalize_timestamp_ns(df: pd.DataFrame, col: str = "timestamp") -> pd.DataFrame:
    out = df.copy()
    if col not in out.columns:
        raise KeyError(f"Missing timestamp column: {col}")

    if pd.api.types.is_datetime64_any_dtype(out[col]):
        out[col] = out[col].astype("int64")
    else:
        values = pd.to_numeric(out[col])
        # Heuristic: millisecond timestamps are usually around 1e12-1e13.
        # Nanosecond timestamps are usually around 1e18.
        if values.dropna().abs().median() < 10**15:
            values = values * 1_000_000
        out[col] = values.astype("int64")

    return out.sort_values(col).reset_index(drop=True)
