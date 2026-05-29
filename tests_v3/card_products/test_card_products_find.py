"""Ported from tests/card_products/test_card_products_find.py.

Tests the ``get_cardproducts_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.card_products.test_card_products_create import card_product_body


def test_card_products_find_success(api, client):
    """Should successfully find a card product."""

    api.queue(
        "/cardproducts",
        card_product_body("My Card Product", "2019-02-01", token="cp1"),
        status_code=201,
    )
    card_product = client.post_cardproducts(data={"name": "My Card Product"})

    api.queue(
        f"/cardproducts/{card_product.token}",
        card_product_body(card_product.name, "2019-02-01", token=card_product.token),
    )

    found = client.get_cardproducts_token(token=card_product.token)

    assert found is not None, "No card products were found"
    assert found.token == card_product.token, "Card returned has wrong token"
    assert found.name == card_product.name, "Card returned has wrong name"


def test_card_products_find_failure(api, client):
    """Testing expected behavior when a card product is not found."""

    api.queue_error("/cardproducts/not_a_card_product_token", status_code=404)

    with pytest.raises(APIError):
        client.get_cardproducts_token(token="not_a_card_product_token")
