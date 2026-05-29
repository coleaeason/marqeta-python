"""Ported from tests/funding_sources/test_funding_sources_ach_verification_amounts.py.

Tests the ``get_fundingsources_ach_fundingsourcetoken_verificationamounts``
endpoint.
"""

import pytest

from tests_v3.conftest import APIError


def test_ach_verification_amounts_user(api, client):
    """Retrieves the verification amounts for a user funding source."""

    token = "ach_user"
    api.queue(
        f"/fundingsources/ach/{token}/verificationamounts",
        {"verify_amount1": 0.12, "verify_amount2": 0.34, "active": False},
    )

    amounts = client.get_fundingsources_ach_fundingsourcetoken_verificationamounts(
        funding_source_token=token
    )

    assert 0 < amounts.verify_amount1 < 1, (
        "First verification amount not within expected range"
    )
    assert 0 < amounts.verify_amount2 < 1, (
        "Second verification amount not within expected range"
    )


def test_ach_verification_amounts_fail(api, client):
    """Tests behavior when can not get verification amounts."""

    api.queue_error(
        "/fundingsources/ach/not_a_funding_source_token/verificationamounts",
        status_code=404,
    )

    with pytest.raises(APIError):
        client.get_fundingsources_ach_fundingsourcetoken_verificationamounts(
            funding_source_token="not_a_funding_source_token"
        )
