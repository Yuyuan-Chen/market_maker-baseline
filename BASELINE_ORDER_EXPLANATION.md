# Baseline Order Explanation

Each simulated order produces:

| field | meaning |
|---|---|
| quote_id | unique order id |
| side | bid or ask |
| decision_ts | quote decision timestamp |
| submit_ts | order submission timestamp |
| active_ts | first timestamp at which fill is eligible |
| expiry_ts | last timestamp at which fill is eligible |
| quote_price | order price |
| size | order size |
| queue_ahead | estimated queue ahead |
| final_state | fill or expire |
| fill_ts | fill timestamp, or -1 if not filled |
| fill_reason | Through, Queue, or Expired |
| explanation | human-readable explanation |

## Filled by Through

The order is filled because the market moved through the quoted price after the order became active.

## Filled by Queue

The order is filled because enough opposing aggressive volume traded at the quoted price to consume queue ahead plus own size.

## Expired

The order is not filled because no conservative fill evidence appears during the active window.
