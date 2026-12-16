"""Ported from tests/cards/test_cards_create.py.

Tests the ``post_cards`` endpoint, which returns a ``CardResponse``.
"""

import re

from tests_v3.cards.helpers import card_body
from tests_v3.helpers import verify_card_response

CARD_REQUEST = {
    "card_product_token": "card_product_token",
    "user_token": "user_token",
}


def test_create_minimum(api, client):
    """Minimal card creation test."""

    api.queue("/cards", card_body(), status_code=201)

    card = client.post_cards(data=CARD_REQUEST)

    expected = {}
    expected.update(CARD_REQUEST)
    expected["pin_is_set"] = False
    expected["state"] = "UNACTIVATED"
    expected["state_reason"] = "New card"
    expected["fulfillment_status"] = "ISSUED"
    expected["instrument_type"] = "VIRTUAL_PAN"
    expected["expedite"] = False
    expected["metadata"] = {}

    verify_card_response(card, expected)


def test_create_show_cvv_true(api, client):
    """Creates a card and shows the cvv in the response."""

    api.queue("/cards", card_body(cvv_number="123"), status_code=201)

    card = client.post_cards(data=CARD_REQUEST, show_cvv_number=True)

    verify_card_response(card, CARD_REQUEST)
    assert re.search(r"\d{3}", card.cvv_number), (
        "CVV number did not match expected format"
    )


def test_create_show_cvv_false(api, client):
    """Creates a card and doesn't show the cvv in the response."""

    api.queue("/cards", card_body(cvv_number=None), status_code=201)

    card = client.post_cards(data=CARD_REQUEST, show_cvv_number=False)

    verify_card_response(card, CARD_REQUEST)
    assert card.cvv_number is None, "CVV number seen in the card response"


def test_create_show_pan_true(api, client):
    """Creates a card and shows the entire PAN in the response."""

    api.queue("/cards", card_body(pan="1111111111111234"), status_code=201)

    card = client.post_cards(data=CARD_REQUEST, show_pan=True)

    verify_card_response(card, CARD_REQUEST)
    assert re.search(r"\d{16}", card.pan), "Full PAN was not shown"


def test_create_show_pan_false(api, client):
    """Creates a card and shows a masked PAN in the response."""

    api.queue("/cards", card_body(pan="111111______1234"), status_code=201)

    card = client.post_cards(data=CARD_REQUEST, show_pan=False)

    verify_card_response(card, CARD_REQUEST)
    assert re.search(r"\d{6}_{6}\d{4}", card.pan), "Masked PAN was not shown"


def test_create_show_cvv_and_pan(api, client):
    """Creates a card and shows both the CVV and full PAN in the response."""

    api.queue(
        "/cards",
        card_body(cvv_number="123", pan="1111111111111234"),
        status_code=201,
    )

    card = client.post_cards(data=CARD_REQUEST, show_cvv_number=True, show_pan=True)

    verify_card_response(card, CARD_REQUEST)
    assert re.search(r"\d{3}", card.cvv_number)
    assert re.search(r"\d{16}", card.pan)
