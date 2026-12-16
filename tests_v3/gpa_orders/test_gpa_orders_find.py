"""Ported from tests/gpa_orders/test_gpa_orders_find.py.

Tests the ``get_gpaorders_token`` endpoint.
"""

from tests_v3.gpa_orders.helpers import gpa_order_body, verify_gpa_order


def _create_and_find(api, client, funding_source_token):
    gpa_request = {
        "user_token": "u1",
        "amount": 100.0,
        "currency_code": "USD",
        "funding_source_token": funding_source_token,
    }
    api.queue(
        "/gpaorders",
        gpa_order_body(token="order1", funding_source_token=funding_source_token),
        status_code=201,
    )
    order = client.post_gpaorders(data=gpa_request)

    api.queue(
        f"/gpaorders/{order.token}",
        gpa_order_body(token=order.token, funding_source_token=funding_source_token),
    )
    found = client.get_gpaorders_token(token=order.token)
    return order, found


def test_gpa_orders_find_payment_card_user(api, client):
    """Finds a gpa order funded by a user payment card."""

    order, found = _create_and_find(api, client, "pc1")
    verify_gpa_order(found, {"token": order.token})


def test_gpa_orders_find_ach_user(api, client):
    """Finds a gpa order funded by a user ach."""

    order, found = _create_and_find(api, client, "ach1")
    verify_gpa_order(found, {"token": order.token})


def test_gpa_orders_find_program_user(api, client):
    """Finds a gpa order funded by a user program."""

    order, found = _create_and_find(api, client, "program1")
    verify_gpa_order(found, {"token": order.token})
