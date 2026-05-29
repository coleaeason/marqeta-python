"""Ported from tests/gpa_orders/test_gpa_orders_create.py.

Tests the ``post_gpaorders`` endpoint.
"""

from tests_v3.gpa_orders.helpers import gpa_order_body, verify_gpa_order


def test_gpa_orders_create_payment_card_user(api, client):
    """Creates a gpa order funded by a user payment card."""

    gpa_request = {
        "user_token": "u1",
        "amount": 100.0,
        "currency_code": "USD",
        "funding_source_token": "pc1",
        "funding_source_address_token": "addr1",
    }
    api.queue(
        "/gpaorders",
        gpa_order_body(amount=100.0, currency_code="USD", funding_source_token="pc1"),
        status_code=201,
    )

    order = client.post_gpaorders(data=gpa_request)

    verify_gpa_order(
        order, gpa_request, skip=("user_token", "funding_source_address_token")
    )


def test_gpa_orders_create_ach_user(api, client):
    """Creates a gpa order funded by a user ach."""

    gpa_request = {
        "user_token": "u1",
        "amount": 100.0,
        "currency_code": "USD",
        "funding_source_token": "ach1",
    }
    api.queue(
        "/gpaorders",
        gpa_order_body(amount=100.0, currency_code="USD", funding_source_token="ach1"),
        status_code=201,
    )

    order = client.post_gpaorders(data=gpa_request)

    verify_gpa_order(order, gpa_request, skip=("user_token",))


def test_gpa_orders_create_program_user(api, client):
    """Creates a gpa order funded by a program."""

    gpa_request = {
        "user_token": "u1",
        "amount": 100.0,
        "currency_code": "USD",
        "funding_source_token": "program1",
    }
    api.queue(
        "/gpaorders",
        gpa_order_body(
            amount=100.0, currency_code="USD", funding_source_token="program1"
        ),
        status_code=201,
    )

    order = client.post_gpaorders(data=gpa_request)

    # funding_source_token is masked for program funding sources.
    verify_gpa_order(order, gpa_request, skip=("user_token", "funding_source_token"))
