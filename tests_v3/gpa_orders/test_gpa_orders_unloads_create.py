"""Ported from tests/gpa_orders/test_gpa_orders_unloads_create.py.

Tests the ``post_gpaorders_unloads`` endpoint.
"""

from tests_v3.gpa_orders.helpers import (
    gpa_order_body,
    gpa_return_body,
    verify_gpa_return,
)


def test_gpa_orders_unloads_create_payment_card_user(api, client):
    """Creates a gpa unload for an order funded by a user payment card."""

    api.queue("/gpaorders", gpa_order_body(token="order1"), status_code=201)
    order = client.post_gpaorders(
        data={
            "user_token": "u1",
            "amount": 100.0,
            "currency_code": "USD",
            "funding_source_token": "pc1",
            "funding_source_address_token": "addr1",
        }
    )

    unload_request_model = {"original_order_token": order.token, "amount": 50.0}
    api.queue(
        "/gpaorders/unloads",
        gpa_return_body(original_order_token=order.token, amount=50.0),
        status_code=201,
    )

    gpa_return = client.post_gpaorders_unloads(data=unload_request_model)

    verify_gpa_return(gpa_return, unload_request_model)
