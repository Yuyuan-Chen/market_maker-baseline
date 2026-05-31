# Full Raw-to-Final V2.7 Reproduction Status

## Final status

FULL_RAW_TO_FINAL_RUN_COMPLETED = True

The full raw-to-final reproduction was executed successfully in the research workspace.

## Pipeline

    raw .data/.csv
    -> Stage 1 raw_l2/raw_trade/events
    -> Stage 2 training candidates
    -> final workspace
    -> V2.7 final backtest
    -> recomputed risk metrics

## Final metrics

| metric | value |
|---|---:|
| best_mode | V2.7_L050_P25_Target520 |
| test_days | 24 |
| date_min | 2026-01-08 |
| date_max | 2026-01-31 |
| final_equity | 8348.787310001164 |
| total_turnover_x | 551.4727462000001 |
| total_filled | 6893 |
| max_drawdown_abs | 17515.786077499266 |
| sharpe_daily_annualized | 2.0690487447727848 |
| calmar | 0.4766435986978623 |
| zero_fill_days | 1 |
| daily_target_hit_days | 21 |
| turnover_pass | True |
| profit_pass | True |
| final_pass | True |

## Runtime

The full run took approximately 5736.66 seconds in the original cloud research environment.

## Important note

The lightweight submission package does not include the large raw market data files.

To rerun the full raw-to-final reproduction, the original 31-day raw .data and .csv files are required.
