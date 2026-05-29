"""Shared helpers and response builders for the gpa_orders suite."""

from __future__ import annotations

GPA_ORDER_EXPECTED_ATTRIBUTES = [
    "token",
    "amount",
    "created_time",
    "last_modified_time",
    "transaction_token",
    "state",
    "response",
    "funding",
    "funding_source_token",
    "currency_code",
]


def verify_gpa_order(response, verify, *, skip=()):
    for attribute in GPA_ORDER_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if attribute in skip or not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


GPA_RETURN_EXPECTED_ATTRIBUTES = [
    "token",
    "amount",
    "created_time",
    "last_modified_time",
    "transaction_token",
    "state",
    "response",
    "funding",
    "funding_source_token",
    "original_order_token",
]


def verify_gpa_return(response, verify):
    for attribute in GPA_RETURN_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if not hasattr(response, attribute):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def gpa_order_body(**overrides):
    body = {
        "token": "gpa_order_token",
        "amount": 100.0,
        "currency_code": "USD",
        "funding_source_token": "fs_token",
        "transaction_token": "txn_token",
        "state": "COMPLETION",
        "response": {"code": "0000", "memo": "Approved"},
        "funding": {
            "amount": 100.0,
            "source": {
                "active": True,
                "created_time": "2021-01-01T00:00:00Z",
                "is_default_account": False,
                "last_modified_time": "2021-01-01T00:00:00Z",
                "token": "fs_token",
                "type": "paymentcard",
            },
        },
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def gpa_return_body(**overrides):
    body = {
        "token": "gpa_return_token",
        "amount": 50.0,
        "original_order_token": "gpa_order_token",
        "funding_source_token": "fs_token",
        "funding_source_address_token": "addr_token",
        "transaction_token": "txn_token",
        "state": "COMPLETION",
        "response": {"code": "0000", "memo": "Approved"},
        "funding": {
            "amount": 50.0,
            "source": {
                "active": True,
                "created_time": "2021-01-01T00:00:00Z",
                "is_default_account": False,
                "last_modified_time": "2021-01-01T00:00:00Z",
                "token": "fs_token",
                "type": "paymentcard",
            },
        },
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def list_body(items):
    return {
        "count": len(items),
        "start_index": 0,
        "end_index": len(items) - 1 if items else 0,
        "is_more": False,
        "data": items,
    }
