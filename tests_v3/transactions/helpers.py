"""Shared helpers and response builders for the transactions suite."""

from __future__ import annotations

TRANSACTION_EXPECTED_ATTRIBUTES = [
    "type_",
    "state",
    "token",
    "user_token",
    "acting_user_token",
    "card_token",
    "gpa",
    "duration",
    "created_time",
    "user_transaction_time",
    "settlement_date",
    "request_amount",
    "amount",
    "currency_code",
    "response",
    "network",
    "acquirer_fee_amount",
    "acquirer",
    "user",
    "card",
    "card_acceptor",
]


def verify_transaction_model(response, verify):
    assert response.__class__.__name__ == "TransactionModel", (
        "Unexpected response found"
    )

    for attribute in TRANSACTION_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )

    for attribute, expected in verify.items():
        # The original model exposed `type`; the new model uses `type_`.
        actual_attr = "type_" if attribute == "type" else attribute
        assert getattr(response, actual_attr) == expected, (
            f"{attribute} does not match the expected value"
        )


def transaction_body(**overrides):
    body = {
        "token": "txn_token",
        "type": "authorization",
        "state": "PENDING",
        "user_token": "u1",
        "acting_user_token": "u1",
        "card_token": "card1",
        "gpa": {},
        "duration": 100,
        "created_time": "2021-01-01T00:00:00Z",
        "user_transaction_time": "2021-01-01T00:00:00Z",
        "settlement_date": "2021-01-02T00:00:00Z",
        "request_amount": 100.0,
        "amount": 100.0,
        "currency_code": "USD",
        "response": {"code": "0000", "memo": "Approved"},
        "network": "DISCOVER",
        "acquirer_fee_amount": 0.0,
        "acquirer": {},
        "user": {},
        "card": {},
        "card_acceptor": {},
    }
    body.update(overrides)
    return body


def list_body(items, *, is_more=False, start_index=0, count=None):
    actual_count = count if count is not None else len(items)
    return {
        "count": actual_count,
        "start_index": start_index,
        "end_index": start_index + actual_count - 1 if actual_count else 0,
        "is_more": is_more,
        "data": items,
    }
