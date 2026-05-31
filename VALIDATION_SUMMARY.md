# Validation Summary

## Final status

The clean reproduction pipeline has passed the core validation chain.

## Validated stages

| stage | result |
|---|---:|
| One-day raw-to-cands reproduction | PASS |
| 1-7 training cands reproduction | PASS |
| Final-only V2.7 rerun | PASS |
| 8-31 test-period Stage 1 reproduction | PASS |
| Clean isolated V2.7 final run | PASS |

## Best V2.7 mode

`V2.7_L050_P25_Target520`

## Key metrics

| metric | value |
|---|---:|
| final_equity | 8348.787310001164 |
| total_turnover_x | 551.4727462000001 |
| sharpe_daily_annualized | 2.0690487447727848 |
| calmar | 0.4766435986978623 |
| final_pass | True |

## Interpretation

The clean pipeline can rebuild the training and test assets required for the V2.7 strategy and reproduce the final result in an isolated workspace.

Small floating-point tail differences were handled with a tolerance-based comparison. Schema differences involving `expiry_ts` were accepted only when common columns matched exactly.

<!-- FULL_RAW_TO_FINAL_VALIDATION -->

## Full raw-to-final reproduction

A full raw-to-final reproduction has been executed successfully in the research workspace.

Pipeline:

    raw .data/.csv
    -> Stage 1 raw_l2/raw_trade/events
    -> Stage 2 training candidates
    -> V2.7 final backtest
    -> recomputed risk metrics

Final status:

    FULL_RAW_TO_FINAL_RUN_COMPLETED = True
    turnover_pass = True
    profit_pass = True
    final_pass = True

Key metrics:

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
| final_pass | True |

The full reproduction artifacts are stored under:

    reports/full_raw_to_final/
