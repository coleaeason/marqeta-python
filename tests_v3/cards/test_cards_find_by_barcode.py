"""Ported from tests/cards/test_cards_find_by_barcode.py.

Tests the ``get_cards_barcode_barcode`` endpoint.
"""

import pytest

from tests_v3.cards.helpers import card_body
from tests_v3.conftest import APIError


def test_find_by_barcode_positive(api, client):
    """Test behavior when find_by_barcode should return a result."""

    api.queue("/cards", card_body(barcode="987654321"), status_code=201)
    card = client.post_cards(data={"card_product_token": "cp1", "user_token": "u1"})

    api.queue(f"/cards/barcode/{card.barcode}", card_body(barcode=card.barcode))

    card_found = client.get_cards_barcode_barcode(barcode=card.barcode)

    assert card_found.barcode == card.barcode, "Incorrect card returned by find"


def test_find_by_barcode_negative(api, client):
    """Test behavior when find_by_barcode should not return a result."""

    api.queue_error("/cards/barcode/not_a_barcode", status_code=404)

    with pytest.raises(APIError):
        client.get_cards_barcode_barcode(barcode="not_a_barcode")
