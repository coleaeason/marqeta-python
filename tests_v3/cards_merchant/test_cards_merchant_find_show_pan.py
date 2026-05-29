"""Ported from tests/cards_merchant/test_cards_merchant_find_show_pan.py.

See ``test_cards_merchant_create`` for why these go through the low-level
``client.client.request`` helper against ``/cards/merchant/{token}/showpan``.
"""

import re

import pytest

from src.marqeta import schemas
from tests_v3.conftest import APIError
from tests_v3.cards.helpers import card_body


def find_for_merchant_show_pan(client, merchant_token):
    return client.client.request(
        "GET",
        f"/cards/merchant/{merchant_token}/showpan",
        response_map={200: schemas.CardResponse},
    )


def test_cards_merchant_find_show_pan_success(api, client):
    """Test showing the whole pan for a merchant card that exists."""

    api.queue(
        "/cards/merchant/merchant_token/showpan",
        card_body(pan="1111111111111234"),
    )

    found = find_for_merchant_show_pan(client, "merchant_token")

    assert re.compile(r"\d{16}").match(found.pan), (
        f"PAN {found.pan} does not match expected pattern"
    )


def test_cards_merchant_find_show_pan_fail(api, client):
    """Tests behavior when merchant card is not found."""

    api.queue_error("/cards/merchant/not_a_merchant_token/showpan", status_code=404)

    with pytest.raises(APIError):
        find_for_merchant_show_pan(client, "not_a_merchant_token")
