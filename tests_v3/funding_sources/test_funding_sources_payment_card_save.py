"""Ported from tests/funding_sources/test_funding_sources_payment_card_save.py.

Tests the ``put_fundingsources_fundingsourcetoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    payment_card_body,
    verify_payment_card_response,
)


UPDATE_REQUEST = {"exp_date": "0424"}


def test_payment_card_save_user(api, client):
    """Updates a payment card for a user."""

    token = "pc_user"
    api.queue(
        f"/fundingsources/paymentcard/{token}",
        payment_card_body(token=token, exp_date="0424", user_token="u1"),
    )

    updated = client.put_fundingsources_fundingsourcetoken(
        funding_source_token=token, data=UPDATE_REQUEST
    )

    verify_payment_card_response(updated, {"token": token, "exp_date": "0424"})


def test_payment_card_save_business(api, client):
    """Updates a payment card for a business."""

    token = "pc_business"
    api.queue(
        f"/fundingsources/paymentcard/{token}",
        payment_card_body(token=token, exp_date="0424", business_token="b1"),
    )

    updated = client.put_fundingsources_fundingsourcetoken(
        funding_source_token=token, data=UPDATE_REQUEST
    )

    verify_payment_card_response(updated, {"token": token, "exp_date": "0424"})


def test_payment_card_save_error_token(api, client):
    """Tests error handling when a bad payment card token is passed."""

    api.queue_error(
        "/fundingsources/paymentcard/not_a_payment_card_token", status_code=404
    )

    with pytest.raises(APIError):
        client.put_fundingsources_fundingsourcetoken(
            funding_source_token="not_a_payment_card_token", data=UPDATE_REQUEST
        )


def test_payment_card_save_error_request(api, client):
    """Tests error handling when a bad update request is passed."""

    token = "pc_user"
    api.queue_error(f"/fundingsources/paymentcard/{token}", status_code=400)

    with pytest.raises(APIError):
        client.put_fundingsources_fundingsourcetoken(
            funding_source_token=token, data={}
        )
