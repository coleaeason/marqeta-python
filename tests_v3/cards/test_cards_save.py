"""Ported from tests/cards/test_cards_save.py.

Tests the ``put_cards_token`` endpoint.
"""

import pytest

from tests_v3.cards.helpers import card_body
from tests_v3.conftest import APIError


def _create_card(api, client):
    api.queue("/cards", card_body(token="card1"), status_code=201)
    return client.post_cards(data={"card_product_token": "cp1", "user_token": "u1"})


def test_cards_save_metadata(api, client):
    """Updates the metadata value for a card."""

    card = _create_card(api, client)

    card_update_request = {"token": card.token, "metadata": {"prop1": "Red nose"}}

    api.queue(
        f"/cards/{card.token}",
        card_body(token=card.token, metadata={"prop1": "Red nose"}),
    )

    updated_card = client.put_cards_token(token=card.token, data=card_update_request)

    assert updated_card.metadata is not None, (
        "Metadata section not found in updated card"
    )
    assert updated_card.metadata.get("prop1") is not None, (
        "prop1 not found in the metadata"
    )
    assert updated_card.metadata["prop1"] == card_update_request["metadata"]["prop1"], (
        "Updated card metadata does not match expected value"
    )


def test_cards_save_minimum_request(api, client):
    """Updates a card without specifying any update values."""

    card = _create_card(api, client)

    api.queue(f"/cards/{card.token}", card_body(token=card.token))

    updated_card = client.put_cards_token(token=card.token, data={})

    assert updated_card.token == card.token


def test_cards_save_bad_update_request(api, client):
    """Update a card with a bad card token."""

    card_update_request = {"metadata": {"prop1": "Red nose"}}

    api.queue_error("/cards/not_a_card_token", status_code=404)

    with pytest.raises(APIError):
        client.put_cards_token(token="not_a_card_token", data=card_update_request)
