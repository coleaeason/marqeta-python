"""Ported from tests/funding_sources/test_funding_sources_addresses_list_for_user.py.

Tests the ``get_fundingsources_addresses_user_usertoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    address_body,
    card_holder_address_model,
    list_body,
    verify_address_response,
)


def test_addresses_list_for_user_one(api, client):
    """Tests when one funding source address should be returned."""

    user_token = "u1"
    model = card_holder_address_model()
    api.queue(
        f"/fundingsources/addresses/user/{user_token}",
        list_body([address_body(is_default_address=True, **model)]),
    )

    result = client.get_fundingsources_addresses_user_usertoken(user_token=user_token)

    assert len(result.data) == 1, "Unexpected number of addresses retrieved"
    verify_address_response(result.data[0], model)
    assert result.data[0].is_default_address, "Address defined is not the default"


def test_addresses_list_for_user_two(api, client):
    """Tests when two funding source addresses should be returned."""

    user_token = "u1"
    address_one = card_holder_address_model()
    address_two = {
        "first_name": "O",
        "last_name": "PD",
        "address_1": "455 7th St.",
        "city": "Oakland",
        "state": "CA",
        "zip": "94612",
        "country": "USA",
    }
    api.queue(
        f"/fundingsources/addresses/user/{user_token}",
        list_body(
            [
                address_body(token="a1", **address_one),
                address_body(token="a2", **address_two),
            ]
        ),
    )

    result = client.get_fundingsources_addresses_user_usertoken(user_token=user_token)

    assert len(result.data) == 2, "Unexpected number of addresses retrieved"

    by_first = {addr.first_name: addr for addr in result.data}
    verify_address_response(by_first[address_one["first_name"]], address_one)
    verify_address_response(by_first[address_two["first_name"]], address_two)


def test_addresses_list_for_user_zero(api, client):
    """Tests when no funding source addresses should be returned."""

    user_token = "u1"
    api.queue_error(
        f"/fundingsources/addresses/user/{user_token}", status_code=404
    )

    with pytest.raises(APIError):
        client.get_fundingsources_addresses_user_usertoken(user_token=user_token)
