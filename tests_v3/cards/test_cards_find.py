"""Ported from tests/cards/test_cards_find.py.

Tests the ``get_cards_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.cards.helpers import card_body


def test_card_find_success(api, client):
    """Look for a card that exists."""

    api.queue(
        "/cards",
        card_body(token="card1", user_token="u1", card_product_token="cp1"),
        status_code=201,
    )
    card = client.post_cards(
        data={"card_product_token": "cp1", "user_token": "u1"}
    )

    api.queue(
        f"/cards/{card.token}",
        card_body(token=card.token, user_token="u1", card_product_token="cp1"),
    )

    result = client.get_cards_token(token=card.token)

    assert result.user_token == "u1"
    assert result.card_product_token == "cp1"
    assert result.token == card.token


def test_card_find_fail(api, client):
    """Look for a card that does not exist."""

    api.queue_error("/cards/not_a_card_token", status_code=404)

    with pytest.raises(APIError):
        client.get_cards_token(token="not_a_card_token")
