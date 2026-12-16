"""Ported from tests/funding_sources/test_funding_sources_addresses_save.py.

Tests the ``put_fundingsources_addresses_fundingsourceaddresstoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import address_body, verify_address_response


def address_update():
    return {
        "first_name": "Sparkle",
        "last_name": "Fairy",
        "address_1": "699 Bellevue Ave",
        "city": "Oakland",
        "state": "CA",
        "zip": "94610",
        "country": "USA",
    }


def test_addresses_save_user(api, client):
    """Updates the funding source address for a user."""

    token = "addr_user"
    api.queue(
        f"/fundingsources/addresses/{token}",
        address_body(token=token, **address_update()),
    )

    updated = client.put_fundingsources_addresses_fundingsourceaddresstoken(
        funding_source_address_token=token, data=address_update()
    )

    verify_address_response(updated, address_update())


def test_addresses_save_business(api, client):
    """Updates the funding source address for a business."""

    token = "addr_business"
    api.queue(
        f"/fundingsources/addresses/{token}",
        address_body(token=token, **address_update()),
    )

    updated = client.put_fundingsources_addresses_fundingsourceaddresstoken(
        funding_source_address_token=token, data=address_update()
    )

    verify_address_response(updated, address_update())


def test_addresses_save_bad_token(api, client):
    """Verifies the behavior is correct when a bad address token is used."""

    api.queue_error("/fundingsources/addresses/not_an_address_token", status_code=404)

    with pytest.raises(APIError):
        client.put_fundingsources_addresses_fundingsourceaddresstoken(
            funding_source_address_token="not_an_address_token", data=address_update()
        )
