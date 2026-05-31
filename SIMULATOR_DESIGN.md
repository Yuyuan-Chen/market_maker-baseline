# Minimal Latency + Queue + Expiry Simulator

## Goal

The simulator provides a conservative approximation of maker-order fills using only market data.

## Core assumptions

- The strategy observes the market at `decision_ts`.
- The order becomes active only after latency: `active_ts = decision_ts + latency_ms`.
- The order expires at: `expiry_ts = active_ts + expiry_ms`.
- Fills are checked only in `[active_ts, expiry_ts]`.

## Bid fill logic

A bid order fills if either:

1. Price-through:
   - future best bid falls below our bid price.
2. Queue exhaustion:
   - enough sell trades occur at our bid price to consume `queue_ahead + own_size`.

## Ask fill logic

An ask order fills if either:

1. Price-through:
   - future best ask rises above our ask price.
2. Queue exhaustion:
   - enough buy trades occur at our ask price to consume `queue_ahead + own_size`.

## Expiry

If neither price-through nor queue exhaustion happens before `expiry_ts`, the order is marked as expired.

## Conservative principle

The simulator does not assume hidden fills. It requires observable evidence from future order book movement or aggressive trades.
