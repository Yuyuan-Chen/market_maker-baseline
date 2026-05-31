from mm_baseline.schema import OrderLifecycleEvent, OrderState


def test_lifecycle_event_to_dict():
    event = OrderLifecycleEvent(
        quote_id=1,
        side="bid",
        state=OrderState.ACTIVE,
        ts=100,
        price=100.0,
        size=1.0,
    )
    d = event.to_dict()
    assert d["state"] == "active"
    assert d["quote_id"] == 1
