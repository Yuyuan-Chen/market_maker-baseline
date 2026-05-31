import os
import sys
import subprocess
from pathlib import Path

import pandas as pd


REPO = Path(__file__).resolve().parents[1]


def section(title: str):
    print("\n" + "=" * 100)
    print(title)
    print("=" * 100)


def run_tests():
    section("1. Unit tests")

    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO / "src")

    cmd = [sys.executable, "-m", "pytest", "-q"]
    print("[RUN]", " ".join(cmd))

    p = subprocess.run(cmd, cwd=REPO, env=env)
    if p.returncode != 0:
        raise SystemExit(p.returncode)


def print_full_result():
    section("2. Reproduced V2.7 final backtest result")

    metrics_path = REPO / "reports" / "full_raw_to_final" / "v27_key_metrics.csv"
    status_path = REPO / "reports" / "full_raw_to_final" / "FULL_RAW_TO_FINAL_STATUS.md"

    if not metrics_path.exists():
        print("[WARN] metrics file not found:", metrics_path)
        print("[WARN] This package may not include full raw-to-final report artifacts.")
        return

    df = pd.read_csv(metrics_path)
    row = df.iloc[0].to_dict()

    fields = [
        "best_mode",
        "test_days",
        "date_min",
        "date_max",
        "final_equity",
        "total_turnover_x",
        "total_filled",
        "max_drawdown_abs",
        "sharpe_daily_annualized",
        "calmar",
        "zero_fill_days",
        "daily_target_hit_days",
        "turnover_pass",
        "profit_pass",
        "final_pass",
    ]

    for f in fields:
        if f in row:
            print(f"{f}: {row[f]}")

    if status_path.exists():
        print("\nStatus file:", status_path.relative_to(REPO))


def print_full_reproduction_note():
    section("3. Full raw-to-final rerun note")

    print(
        "The command above displays the already reproduced final result.\n"
        "To rerun the complete raw-to-final pipeline, the original 31-day raw market data files are required.\n\n"
        "Expected raw data pattern:\n"
        "  BTC-USDT-SWAP-L2orderbook-400lv-YYYY-MM-DD.data\n"
        "  BTC-USDT-SWAP-trades-YYYY-MM-DD.csv\n\n"
        "Expected full pipeline:\n"
        "  raw .data/.csv -> Stage 1 assets -> training cands -> V2.7 final -> metrics\n\n"
        "If the full research workspace is available, run:\n"
        "  bash research_full_reproduction/run_full_from_raw.sh"
    )


def main():
    section("Market Making Baseline Submission")

    print("Repository:", REPO)
    print("Python:", sys.executable)

    run_tests()
    print_full_result()
    print_full_reproduction_note()

    section("RUN_ALL_COMPLETED")
    print("The lightweight repo is runnable and the reproduced final result has been displayed.")


if __name__ == "__main__":
    main()
