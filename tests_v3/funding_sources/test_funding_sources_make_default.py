"""Ported from tests/funding_sources/test_funding_sources_make_default.py.

Tests the ``put_fundingsources_fundingsourcetoken_default`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    payment_card_body,
    verify_payment_card_response,
)


def _make_default(api, client, token):
    api.queue(
        f"/fundingsources/{token}/default",
        payment_card_body(token=token, is_default_account=True),
    )
    return client.put_fundingsources_fundingsourcetoken_default(
        funding_source_token=token, data=None
    )


def test_make_default_payment_card_user(api, client):
    """Makes a user payment card the default."""

    updated = _make_default(api, client, "pc_user_2")
    verify_payment_card_response(updated, {"is_default_account": True})


def test_make_default_ach_user(api, client):
    """Makes a user ach account the default."""

    default = _make_default(api, client, "ach_user_2")
    verify_payment_card_response(default, {"is_default_account": True})


def test_make_default_payment_card_business(api, client):
    """Makes a business payment card the default."""

    updated = _make_default(api, client, "pc_business_2")
    verify_payment_card_response(updated, {"is_default_account": True})


def test_make_default_ach_business(api, client):
    """Makes a business ach account the default."""

    default = _make_default(api, client, "ach_business_2")
    verify_payment_card_response(default, {"is_default_account": True})


def test_make_default_unknown_source(api, client):
    """Verifies behavior when the funding source can not be found."""

    api.queue_error(
        "/fundingsources/not_a_funding_source_token/default", status_code=404
    )

    with pytest.raises(APIError):
        client.put_fundingsources_fundingsourcetoken_default(
            funding_source_token="not_a_funding_source_token", data=None
        )
