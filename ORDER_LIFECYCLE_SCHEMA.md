# Order Lifecycle Schema

The order lifecycle has six states:

```text
decision -> submit -> active -> cancel / fill / expire
```

## 1. decision

The strategy decides whether to quote.

Required fields:

| field | meaning |
|---|---|
| quote_id | unique quote identifier |
| side | bid or ask |
| decision_ts | timestamp when the decision is made |
| quote_price | proposed order price |
| size | proposed order size |
| signal_snapshot | optional strategy features at decision time |

## 2. submit

The order is sent to the venue.

Required fields:

| field | meaning |
|---|---|
| submit_ts | timestamp when the order is submitted |
| latency_ms | assumed submit-to-active latency |
| parent_quote_id | link to decision |

## 3. active

The order is live and can be filled.

Required fields:

| field | meaning |
|---|---|
| active_ts | submit_ts plus latency |
| queue_ahead | estimated visible queue ahead |
| expiry_ts | active_ts plus expiry horizon |

## 4. cancel

The order is cancelled before fill or expiry.

Required fields:

| field | meaning |
|---|---|
| cancel_ts | timestamp of cancel decision or cancel acknowledgement |
| cancel_reason | inventory/risk/signal/expiry/requote |

## 5. fill

The order is filled.

Required fields:

| field | meaning |
|---|---|
| fill_ts | fill timestamp |
| fill_reason | Through or Queue |
| filled_size | filled size |
| fill_price | execution price |

## 6. expire

The order expires without a conservative fill.

Required fields:

| field | meaning |
|---|---|
| expiry_ts | expiry timestamp |
| expire_reason | no price-through or queue exhaustion before expiry |

## Audit fields

Each order should retain enough evidence to explain the final outcome:

| field | meaning |
|---|---|
| quote_id | unique order ID |
| side | bid or ask |
| quote_price | order price |
| decision_ts | decision time |
| active_ts | first eligible fill time |
| expiry_ts | final eligible fill time |
| queue_ahead | queue ahead estimate |
| final_state | fill, cancel, or expire |
| fill_reason | Through, Queue, Expired, Cancelled |
| explanation | human-readable reason |
