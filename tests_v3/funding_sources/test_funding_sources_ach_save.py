"""Ported from tests/funding_sources/test_funding_sources_ach_save.py.

Tests the ``put_fundingsources_ach_fundingsourcetoken`` endpoint (verifying an
ACH funding source with verification amounts).
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import ach_body, verify_ach_response


def test_ach_save_success(api, client):
    """Verifies the ach account with the correct verification amounts."""

    token = "ach_user"
    api.queue(
        f"/fundingsources/ach/{token}/verificationamounts",
        {"verify_amount1": 0.12, "verify_amount2": 0.34},
    )
    amounts = client.get_fundingsources_ach_fundingsourcetoken_verificationamounts(
        funding_source_token=token
    )

    ach_verification = {
        "verify_amount1": amounts.verify_amount1,
        "verify_amount2": amounts.verify_amount2,
    }

    api.queue(
        f"/fundingsources/ach/{token}",
        ach_body(token=token, verification_status="ACH_VERIFIED", active=True),
    )

    result = client.put_fundingsources_ach_fundingsourcetoken(
        funding_source_token=token, data=ach_verification
    )

    verify_ach_response(
        result, {"verification_status": "ACH_VERIFIED", "active": True}
    )


def test_ach_save_fail(api, client):
    """Tries to verify the ach account with incorrect verification amounts."""

    token = "ach_user"
    api.queue(
        f"/fundingsources/ach/{token}/verificationamounts",
        {"verify_amount1": 0.12, "verify_amount2": 0.34},
    )
    amounts = client.get_fundingsources_ach_fundingsourcetoken_verificationamounts(
        funding_source_token=token
    )

    ach_verification = {
        "verify_amount1": amounts.verify_amount1 + 0.01,
        "verify_amount2": amounts.verify_amount2 + 0.01,
    }

    api.queue_error(f"/fundingsources/ach/{token}", status_code=400)

    with pytest.raises(APIError):
        client.put_fundingsources_ach_fundingsourcetoken(
            funding_source_token=token, data=ach_verification
        )


def test_ach_save_unknown_source(api, client):
    """Verifies behavior when the funding source cannot be found."""

    ach_verification = {"verify_amount1": 0.01, "verify_amount2": 0.01}

    api.queue_error("/fundingsources/ach/not_a_funding_source_token", status_code=404)

    with pytest.raises(APIError):
        client.put_fundingsources_ach_fundingsourcetoken(
            funding_source_token="not_a_funding_source_token", data=ach_verification
        )
