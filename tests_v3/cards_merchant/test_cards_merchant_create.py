"""Ported from tests/cards_merchant/test_cards_merchant_create.py.

The deprecated client exposed ``cards.create_for_merchant`` which POSTed to
``/cards/merchant/{token}``. That endpoint is not part of the new generated
client (Marqeta removed it from the OpenAPI spec), so these tests exercise the
same path via the low-level ``client.client.request`` helper, parsing the
response into the generated ``CardResponse`` model.
"""

import pytest

from src.marqeta import schemas
from tests_v3.conftest import APIError
from tests_v3.cards.helpers import card_body
from tests_v3.helpers import verify_card_response


def create_for_merchant(client, merchant_token, data):
    return client.client.request(
        "POST",
        f"/cards/merchant/{merchant_token}",
        response_map={201: schemas.CardResponse},
        data=data,
    )


def test_merchant_card_create_fail(api, client):
    """Check error handling when a merchant card request is missing data."""

    api.queue_error("/cards/merchant/merchant_token", status_code=400)

    with pytest.raises(APIError):
        create_for_merchant(client, "merchant_token", {})


def test_merchant_card_create_success(api, client):
    """Create a merchant card."""

    merchant_card_options = {"card_product_token": "cp1"}

    api.queue(
        "/cards/merchant/merchant_token",
        card_body(card_product_token="cp1"),
        status_code=201,
    )

    merchant_card = create_for_merchant(
        client, "merchant_token", merchant_card_options
    )

    verify_card_response(merchant_card, merchant_card_options)
