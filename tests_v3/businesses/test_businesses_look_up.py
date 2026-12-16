"""Ported from tests/businesses/test_businesses_look_up.py.

Tests the ``post_businesses_lookup`` endpoint, which returns a
``BusinessCardholder``.
"""

import pytest

from tests_v3.conftest import APIError


def test_businesses_look_up_success(api, client):
    """Tests a successful look up."""

    business = {
        "token": "biz_token",
        "active": True,
        "metadata": {},
        "account_holder_group_token": "DEFAULT_AHG",
    }
    api.queue("/businesses/lookup", business)

    found = client.post_businesses_lookup(data={"dda": "1234567890"})

    assert found.token == business["token"]
    assert found.account_holder_group_token == business["account_holder_group_token"]
    assert found.active == business["active"]
    assert found.metadata == business["metadata"]


def test_businesses_look_up_fail(api, client):
    """Tests a failed look up."""

    api.queue_error("/businesses/lookup", status_code=404)

    with pytest.raises(APIError):
        client.post_businesses_lookup(data={"dda": "Not an account number"})
