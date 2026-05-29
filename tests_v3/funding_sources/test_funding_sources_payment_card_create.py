"""Ported from tests/funding_sources/test_funding_sources_payment_card_create.py.

Tests the ``post_fundingsources_paymentcard`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    payment_card_body,
    verify_payment_card_response,
)


PAYMENT_CARD_REQUEST = {
    "account_number": "4112344112344113",
    "cvv_number": "123",
    "exp_date": "0323",
    "zip": "94612",
}


def test_payment_card_create_user(api, client):
    """Creates a payment card for a user."""

    request = {**PAYMENT_CARD_REQUEST, "user_token": "u1"}
    api.queue(
        "/fundingsources/paymentcard",
        payment_card_body(user_token="u1", exp_date="0323"),
        status_code=201,
    )

    payment_card = client.post_fundingsources_paymentcard(data=request)

    verify_payment_card_response(payment_card, {"exp_date": "0323", "user_token": "u1"})


def test_payment_card_create_business(api, client):
    """Creates a payment card for a business."""

    request = {**PAYMENT_CARD_REQUEST, "business_token": "b1"}
    api.queue(
        "/fundingsources/paymentcard",
        payment_card_body(business_token="b1", exp_date="0323"),
        status_code=201,
    )

    payment_card = client.post_fundingsources_paymentcard(data=request)

    verify_payment_card_response(
        payment_card, {"exp_date": "0323", "business_token": "b1"}
    )


def test_payment_card_create_bad_request(api, client):
    """Tests error handling when the card request is missing required data."""

    api.queue_error("/fundingsources/paymentcard", status_code=400)

    with pytest.raises(APIError):
        client.post_fundingsources_paymentcard(data={})
