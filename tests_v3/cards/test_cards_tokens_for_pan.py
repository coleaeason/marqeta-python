"""Ported from tests/cards/test_cards_tokens_for_pan.py.

Tests the ``post_cards_getbypan`` endpoint, which returns a ``PanResponse``.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.cards.helpers import card_body


PAN_EXPECTED_ATTRIBUTES = [
    "created_time",
    "last_modified_time",
    "user_token",
    "card_token",
]


def verify_pan_response(response, verify):
    for attribute in PAN_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        if attribute == "funding_source_token":
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def pan_response_body(**overrides):
    body = {
        "card_token": "card_token",
        "user_token": "user_token",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def test_get_tokens_valid_pan(api, client):
    """Test retrieving tokens with a valid PAN."""

    api.queue("/cards", card_body(token="card1", user_token="u1"), status_code=201)
    card_to_find = client.post_cards(
        data={"card_product_token": "cp1", "user_token": "u1"}
    )

    api.queue(
        f"/cards/{card_to_find.token}/showpan",
        card_body(token=card_to_find.token, pan="1111111111111234", user_token="u1"),
    )
    card_found = client.get_cards_token_showpan(token=card_to_find.token)

    assert card_found.pan is not None, "Card found does not have a PAN"

    api.queue(
        "/cards/getbypan",
        pan_response_body(card_token=card_to_find.token, user_token="u1"),
    )

    tokens = client.post_cards_getbypan(data={"pan": card_found.pan})

    expected = {"user_token": "u1", "card_token": card_to_find.token}
    verify_pan_response(tokens, expected)


def test_get_tokens_invalid_pan(api, client):
    """Test retrieving tokens with an invalid PAN."""

    api.queue_error("/cards/getbypan", status_code=400)

    with pytest.raises(APIError):
        client.post_cards_getbypan(data={"pan": "Not a valid PAN"})
