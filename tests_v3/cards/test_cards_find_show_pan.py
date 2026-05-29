"""Ported from tests/cards/test_cards_find_show_pan.py.

Tests the ``get_cards_token_showpan`` endpoint.
"""

import re

import pytest

from tests_v3.conftest import APIError
from tests_v3.cards.helpers import card_body


def test_find_show_pan_positive(api, client):
    """Tests find that returns a result."""

    api.queue("/cards", card_body(token="card1"), status_code=201)
    card_to_find = client.post_cards(
        data={"card_product_token": "cp1", "user_token": "u1"}
    )

    api.queue(
        f"/cards/{card_to_find.token}/showpan",
        card_body(token=card_to_find.token, pan="1111111111111234"),
    )

    card_found = client.get_cards_token_showpan(token=card_to_find.token)

    assert card_found.pan is not None, "Card found does not have a PAN"
    assert re.compile(r"\d{16}").match(card_found.pan), (
        "PAN does not match expected pattern"
    )


def test_find_show_negative(api, client):
    """Tests find that does not return a result."""

    api.queue_error("/cards/not_a_card_token/showpan", status_code=404)

    with pytest.raises(APIError):
        client.get_cards_token_showpan(token="not_a_card_token")
