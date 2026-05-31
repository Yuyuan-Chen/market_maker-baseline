import argparse
from pathlib import Path

from .audit import add_explanations, explain_by_quote_id
from .baseline import run_baseline


def main():
    parser = argparse.ArgumentParser(description="Market making baseline simulator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_run = sub.add_parser("run-baseline")
    p_run.add_argument("--config", default="config/default.yaml")

    p_exp = sub.add_parser("explain-order")
    p_exp.add_argument("--orders", default="artifacts/baseline_orders.csv")
    p_exp.add_argument("--quote-id", type=int, required=True)

    p_add = sub.add_parser("write-explanations")
    p_add.add_argument("--orders", default="artifacts/baseline_orders.csv")
    p_add.add_argument("--out", default="artifacts/order_explanations.csv")

    args = parser.parse_args()

    if args.cmd == "run-baseline":
        result = run_baseline(args.config)
        print(result.head())
        print(f"orders={len(result)}")

    elif args.cmd == "explain-order":
        print(explain_by_quote_id(args.orders, args.quote_id))

    elif args.cmd == "write-explanations":
        import pandas as pd
        df = pd.read_csv(args.orders)
        out = add_explanations(df)
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(args.out, index=False)
        print(f"saved {args.out}")


if __name__ == "__main__":
    main()
