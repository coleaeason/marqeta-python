"""Ported from tests/cards_merchant/test_cards_merchant_find.py.

See ``test_cards_merchant_create`` for why these go through the low-level
``client.client.request`` helper against ``/cards/merchant/{token}``.
"""

import pytest

from src.marqeta import schemas
from tests_v3.conftest import APIError
from tests_v3.cards.helpers import card_body
from tests_v3.helpers import verify_card_response


def find_for_merchant(client, merchant_token):
    return client.client.request(
        "GET",
        f"/cards/merchant/{merchant_token}",
        response_map={200: schemas.CardResponse},
    )


def test_cards_merchant_find_success(api, client):
    """Test finding a merchant card that exists."""

    api.queue("/cards/merchant/merchant_token", card_body(card_product_token="cp1"))

    found = find_for_merchant(client, "merchant_token")

    verify_card_response(found, {"card_product_token": "cp1"})


def test_cards_merchant_find_failure(api, client):
    """Tests behavior when looking for a merchant card that doesn't exist."""

    api.queue_error("/cards/merchant/not_a_merchant_token", status_code=404)

    with pytest.raises(APIError):
        find_for_merchant(client, "not_a_merchant_token")
