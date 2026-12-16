"""Ported from tests/funding_sources/test_funding_sources_payment_card_find.py.

Tests the ``get_fundingsources_paymentcard_fundingsourcetoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    payment_card_body,
    verify_payment_card_response,
)


def test_payment_card_find_success(api, client):
    """Verifies find returns the correct payment card."""

    token = "pc1"
    api.queue(
        f"/fundingsources/paymentcard/{token}",
        payment_card_body(token=token, exp_date="0323"),
    )

    found = client.get_fundingsources_paymentcard_fundingsourcetoken(
        funding_source_token=token
    )

    verify_payment_card_response(found, {"token": token, "exp_date": "0323"})


def test_payment_card_find_fail(api, client):
    """Tests error handling when payment card is not found."""

    api.queue_error(
        "/fundingsources/paymentcard/not_a_payment_card_token", status_code=404
    )

    with pytest.raises(APIError):
        client.get_fundingsources_paymentcard_fundingsourcetoken(
            funding_source_token="not_a_payment_card_token"
        )
