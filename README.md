# Full Raw-to-Final Reproduction

This folder documents the optional full raw-data reproduction path.

The lightweight submission package can run tests and display the reproduced final result without the large raw data files.

To rerun the complete raw-to-final pipeline, the following are required:

1. Original 31-day raw order book files:

       BTC-USDT-SWAP-L2orderbook-400lv-YYYY-MM-DD.data

2. Original 31-day raw trade files:

       BTC-USDT-SWAP-trades-YYYY-MM-DD.csv

3. The full research reproduction workspace:

       v27_clean_repro/scripts/
       v27_clean_repro/extracted_cells/

Validated full pipeline:

    raw .data/.csv
    -> Stage 1 raw_l2/raw_trade/events
    -> Stage 2 training candidates
    -> final workspace
    -> V2.7 final backtest
    -> risk metrics

Validated final result:

    best_mode: V2.7_L050_P25_Target520
    final_equity: 8348.787310001164
    total_turnover_x: 551.4727462000001
    total_filled: 6893
    sharpe_daily_annualized: 2.0690487447727848
    calmar: 0.4766435986978623
    final_pass: True

The full reproduction run took approximately 5736.66 seconds in the original cloud research environment.
