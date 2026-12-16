"""Shared helpers for the cards test suite."""

from __future__ import annotations


def card_body(**overrides):
    """A CardResponse-shaped dict with sensible defaults."""

    body = {
        "token": "card_token",
        "user_token": "user_token",
        "card_product_token": "card_product_token",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
        "last_four": "1234",
        "pan": "111111______1234",
        "expiration": "0525",
        "expiration_time": "2025-05-31T00:00:00Z",
        "barcode": "123456789",
        "pin_is_set": False,
        "state": "UNACTIVATED",
        "state_reason": "New card",
        "fulfillment_status": "ISSUED",
        "instrument_type": "VIRTUAL_PAN",
        "expedite": False,
        "metadata": {},
    }
    body.update(overrides)
    return body


def card_list_body(cards, *, is_more=False, start_index=0):
    return {
        "count": len(cards),
        "start_index": start_index,
        "end_index": start_index + len(cards) - 1 if cards else 0,
        "is_more": is_more,
        "data": cards,
    }
