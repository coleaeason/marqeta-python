"""Ported from tests/funding_sources/test_funding_sources_addresses_find.py.

Tests the ``get_fundingsources_addresses_fundingsourceaddresstoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import address_body, verify_address_response


def test_funding_sources_addresses_find_user(api, client):
    """Finds a user address."""

    token = "addr_user"
    api.queue(f"/fundingsources/addresses/{token}", address_body(token=token))

    found = client.get_fundingsources_addresses_fundingsourceaddresstoken(
        funding_source_address_token=token
    )

    verify_address_response(found, {"token": token, "first_name": "Marqeta"})


def test_funding_sources_addresses_find_business(api, client):
    """Finds a business address."""

    token = "addr_business"
    api.queue(f"/fundingsources/addresses/{token}", address_body(token=token))

    found = client.get_fundingsources_addresses_fundingsourceaddresstoken(
        funding_source_address_token=token
    )

    verify_address_response(found, {"token": token, "first_name": "Marqeta"})


def test_funding_sources_addresses_find_invalid_token(api, client):
    """Tries a find with a token that does not map to an address."""

    api.queue_error("/fundingsources/addresses/not_an_address_token", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_addresses_fundingsourceaddresstoken(
            funding_source_address_token="not_an_address_token"
        )
