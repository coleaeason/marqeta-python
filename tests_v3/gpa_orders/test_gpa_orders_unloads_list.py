"""Ported from tests/gpa_orders/test_gpa_orders_unloads_list.py.

Tests the ``get_gpaorders_unloads`` endpoint.
"""

from tests_v3.gpa_orders.helpers import gpa_order_body, gpa_return_body, list_body


def test_unloads_list(api, client):
    """Retrieves unloads from the system."""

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
    client.post_gpaorders_unloads(
        data={"original_order_token": order.token, "amount": 50.0}
    )

    api.queue(
        "/gpaorders/unloads",
        list_body([gpa_return_body(token="unload1", original_order_token=order.token)]),
    )

    found = client.get_gpaorders_unloads()

    assert len(found.data) >= 1, "No unloads were found"
