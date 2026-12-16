"""Ported from tests/funding_sources/test_funding_sources_ach_find.py.

Tests the ``get_fundingsources_ach_fundingsourcetoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import ach_body, verify_ach_response


def test_ach_find_success_user(api, client):
    """Tests successful find of a user ach funding source."""

    token = "ach_user"
    api.queue(f"/fundingsources/ach/{token}", ach_body(token=token, user_token="u1"))

    found = client.get_fundingsources_ach_fundingsourcetoken(funding_source_token=token)

    verify_ach_response(found, {"token": token, "user_token": "u1"})


def test_ach_find_success_business(api, client):
    """Tests successful find of a business ach funding source."""

    token = "ach_business"
    api.queue(
        f"/fundingsources/ach/{token}", ach_body(token=token, business_token="b1")
    )

    found = client.get_fundingsources_ach_fundingsourcetoken(funding_source_token=token)

    verify_ach_response(found, {"token": token, "business_token": "b1"})


def test_ach_find_fail(api, client):
    """Tests unsuccessful find of an ach funding source."""

    api.queue_error("/fundingsources/ach/not_a_funding_source_token", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_ach_fundingsourcetoken(
            funding_source_token="not_a_funding_source_token"
        )
