"""Ported from tests/funding_sources/test_funding_sources_addresses_create.py.

Tests the ``post_fundingsources_addresses`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    address_body,
    card_holder_address_model,
    verify_address_response,
)


def test_addresses_create_user(api, client):
    """Create a funding source address for a user."""

    model = {**card_holder_address_model(), "user_token": "u1"}
    api.queue(
        "/fundingsources/addresses",
        address_body(**{k: v for k, v in model.items() if k != "user_token"}),
        status_code=201,
    )

    address = client.post_fundingsources_addresses(data=model)

    verify_address_response(address, model)


def test_addresses_create_business(api, client):
    """Create a funding source address for a business."""

    model = {**card_holder_address_model(), "business_token": "b1"}
    api.queue(
        "/fundingsources/addresses",
        address_body(**{k: v for k, v in model.items() if k != "business_token"}),
        status_code=201,
    )

    address = client.post_fundingsources_addresses(data=model)

    verify_address_response(address, model)


def test_addresses_create_bad_model(api, client):
    """Create a funding source with an address model missing required fields."""

    api.queue_error("/fundingsources/addresses", status_code=400)

    with pytest.raises(APIError):
        client.post_fundingsources_addresses(data=card_holder_address_model())
