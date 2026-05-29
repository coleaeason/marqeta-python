"""Ported from tests/funding_sources/test_funding_sources_list_for_user.py.

Tests the ``get_fundingsources_user_usertoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    funding_account_body,
    list_body,
    verify_funding_account_response,
)


def test_funding_sources_list_for_user_one(api, client):
    """Tests when one funding source is returned."""

    user_token = "u1"
    api.queue(
        f"/fundingsources/user/{user_token}",
        list_body([funding_account_body(token="ach1")]),
    )

    result = client.get_fundingsources_user_usertoken(user_token=user_token)

    assert len(result.data) == 1, "Unexpected number of funding sources returned"
    verify_funding_account_response(result.data[0], {"token": "ach1"})


def test_funding_sources_list_for_user_two(api, client):
    """Tests when two funding sources are returned."""

    user_token = "u1"
    api.queue(
        f"/fundingsources/user/{user_token}",
        list_body(
            [funding_account_body(token="ach1"), funding_account_body(token="ach2")]
        ),
    )

    result = client.get_fundingsources_user_usertoken(user_token=user_token)

    assert len(result.data) == 2, "Unexpected number of funding sources returned"
    tokens = {fs.token for fs in result.data}
    assert tokens == {"ach1", "ach2"}


def test_funding_sources_list_for_user_zero(api, client):
    """Tests when no funding sources are returned."""

    api.queue_error("/fundingsources/user/u1", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_user_usertoken(user_token="u1")


def test_funding_sources_list_for_user_unknown(api, client):
    """Tests when the user is unknown."""

    api.queue_error("/fundingsources/user/not_a_user_token", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_user_usertoken(user_token="not_a_user_token")
