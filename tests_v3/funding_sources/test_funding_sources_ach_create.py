"""Ported from tests/funding_sources/test_funding_sources_ach_create.py.

Tests the ``post_fundingsources_ach`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import ach_body, verify_ach_response


ACH_MODEL = {
    "account_number": "12345678901234567",
    "routing_number": "121042882",
    "name_on_account": "Marqeta QE",
    "account_type": "checking",
}


def basic_verification():
    return {
        "verification_status": "VERIFICATION_PENDING",
        "account_type": ACH_MODEL["account_type"],
        "name_on_account": ACH_MODEL["name_on_account"],
    }


def test_ach_create_for_user(api, client):
    """Creates an ach funding source for a user."""

    request = {**ACH_MODEL, "user_token": "u1"}
    api.queue("/fundingsources/ach", ach_body(user_token="u1"), status_code=201)

    funding_source = client.post_fundingsources_ach(data=request)

    verify = {**basic_verification(), "user_token": "u1"}
    verify_ach_response(funding_source, verify)


def test_ach_create_for_business(api, client):
    """Creates an ach funding source for a business."""

    request = {**ACH_MODEL, "business_token": "b1"}
    api.queue("/fundingsources/ach", ach_body(business_token="b1"), status_code=201)

    funding_source = client.post_fundingsources_ach(data=request)

    verify = {**basic_verification(), "business_token": "b1"}
    verify_ach_response(funding_source, verify)


def test_ach_create_failure(api, client):
    """Tests behavior when ach create fails."""

    api.queue_error("/fundingsources/ach", status_code=400)

    with pytest.raises(APIError):
        client.post_fundingsources_ach(data={})
