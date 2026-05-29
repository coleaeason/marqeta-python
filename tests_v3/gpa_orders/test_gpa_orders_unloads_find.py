"""Ported from tests/gpa_orders/test_gpa_orders_unloads_find.py.

Tests the ``get_gpaorders_unloads_unloadtoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.gpa_orders.helpers import (
    gpa_order_body,
    gpa_return_body,
    verify_gpa_return,
)


def test_gpa_orders_unloads_find_payment_card_user(api, client):
    """Finds a gpa unload for an order funded by a user payment card."""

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

    api.queue(
        "/gpaorders/unloads",
        gpa_return_body(token="unload1", original_order_token=order.token, amount=50.0),
        status_code=201,
    )
    gpa_return = client.post_gpaorders_unloads(
        data={"original_order_token": order.token, "amount": 50.0}
    )

    api.queue(
        f"/gpaorders/unloads/{gpa_return.token}",
        gpa_return_body(
            token=gpa_return.token, original_order_token=order.token, amount=50.0
        ),
    )

    found = client.get_gpaorders_unloads_unloadtoken(unload_token=gpa_return.token)

    verify_gpa_return(found, {"token": gpa_return.token})


def test_gpa_orders_unloads_find_does_not_exist(api, client):
    """Tries to find an unload that doesn't exist."""

    api.queue_error("/gpaorders/unloads/not_an_unload_token", status_code=404)

    with pytest.raises(APIError):
        client.get_gpaorders_unloads_unloadtoken(unload_token="not_an_unload_token")
