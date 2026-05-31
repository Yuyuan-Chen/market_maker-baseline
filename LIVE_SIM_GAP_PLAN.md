# Live-Sim Gap Plan

## Case 1: No real order data

Use shadow mode.

| gap | shadow approach | output |
|---|---|---|
| unknown submit latency | assume fixed latency, test sensitivity grid | latency stress table |
| unknown queue position | use visible top-of-book size as queue ahead | conservative fill estimate |
| unknown cancels | deterministic expiry and requote policy | cancel/expire audit |
| unknown partial fills | treat fills as full only after queue threshold | conservative fill count |
| no exchange ack | active_ts = decision_ts + latency_ms | latency-adjusted audit |

Shadow-mode goal:

- do not send real orders;
- record every theoretical decision;
- compare theoretical fills against subsequent market data;
- estimate false positive and false negative fill risk.

## Case 2: Real order data available

Calibrate the simulator using real submit/ack/cancel/fill events.

| real data field | calibration target |
|---|---|
| submit_ts / ack_ts | latency distribution |
| queue position or order id | queue model |
| partial fill events | partial-fill model |
| cancel request / cancel ack | cancel race model |
| real fill_ts / fill_price | fill precision and slippage |

Calibration steps:

1. Match each live order to the corresponding simulated quote.
2. Estimate submit-to-active latency distribution.
3. Compare simulated fills against real fills.
4. Calibrate queue consumption.
5. Add partial-fill handling.
6. Recompute live-sim gap metrics daily.
