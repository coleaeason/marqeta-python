"""Ported from tests/card_products/test_card_products_save.py.

Tests the ``put_cardproducts_token`` endpoint.
"""

import pytest

from tests_v3.card_products.test_card_products_create import card_product_body
from tests_v3.conftest import APIError


def test_card_products_save_name(api, client):
    """Updates the card product name."""

    api.queue(
        "/cardproducts",
        card_product_body("Original name", "2019-02-01", token="cp1"),
        status_code=201,
    )
    card_product = client.post_cardproducts(data={"name": "Original name"})

    update_options = {"name": "Updated card product name"}
    api.queue(
        f"/cardproducts/{card_product.token}",
        card_product_body(
            "Updated card product name", "2019-02-01", token=card_product.token
        ),
    )

    updated = client.put_cardproducts_token(
        token=card_product.token, data=update_options
    )

    assert updated.name == update_options["name"]


def test_card_products_save_nothing(api, client):
    """Verifies behavior is correct when no update options are specified."""

    api.queue(
        "/cardproducts",
        card_product_body("Same name", "2019-02-01", token="cp1"),
        status_code=201,
    )
    card_product = client.post_cardproducts(data={"name": "Same name"})

    api.queue(
        f"/cardproducts/{card_product.token}",
        card_product_body(card_product.name, "2019-02-01", token=card_product.token),
    )

    updated = client.put_cardproducts_token(token=card_product.token, data={})

    assert updated.name == card_product.name


def test_card_products_save_not_found(api, client):
    """Verifies behavior is correct when the card product is not found."""

    api.queue_error("/cardproducts/not_a_card_product_token", status_code=404)

    with pytest.raises(APIError):
        client.put_cardproducts_token(token="not_a_card_product_token", data={})
