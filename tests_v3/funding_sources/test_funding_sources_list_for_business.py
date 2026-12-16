"""Ported from tests/funding_sources/test_funding_sources_list_for_business.py.

Tests the ``get_fundingsources_business_businesstoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    funding_account_body,
    list_body,
    verify_funding_account_response,
)


def test_funding_sources_list_for_business_one(api, client):
    """Tests when one funding source is returned."""

    business_token = "b1"
    api.queue(
        f"/fundingsources/business/{business_token}",
        list_body([funding_account_body(token="ach1")]),
    )

    result = client.get_fundingsources_business_businesstoken(
        business_token=business_token
    )

    assert len(result.data) == 1, "Unexpected number of funding sources returned"
    verify_funding_account_response(result.data[0], {"token": "ach1"})


def test_funding_sources_list_for_business_two(api, client):
    """Tests when two funding sources are returned."""

    business_token = "b1"
    api.queue(
        f"/fundingsources/business/{business_token}",
        list_body(
            [funding_account_body(token="ach1"), funding_account_body(token="ach2")]
        ),
    )

    result = client.get_fundingsources_business_businesstoken(
        business_token=business_token
    )

    assert len(result.data) == 2, "Unexpected number of funding sources returned"
    tokens = {fs.token for fs in result.data}
    assert tokens == {"ach1", "ach2"}


def test_funding_sources_list_for_business_zero(api, client):
    """Tests when no funding sources are returned."""

    api.queue_error("/fundingsources/business/b1", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_business_businesstoken(business_token="b1")


def test_funding_sources_list_for_business_unknown(api, client):
    """Tests when the business is unknown."""

    api.queue_error("/fundingsources/business/not_a_business_token", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_business_businesstoken(
            business_token="not_a_business_token"
        )


def test_funding_sources_list_for_business_filter_type(api, client):
    """Filters list by type."""

    business_token = "b1"
    api.queue(
        f"/fundingsources/business/{business_token}",
        list_body([funding_account_body(token="pc1", **{"type": "paymentcard"})]),
    )

    result = client.get_fundingsources_business_businesstoken(
        business_token=business_token, type_="paymentcard"
    )

    assert len(result.data) == 1, "Unexpected number of funding sources returned"
    assert result.data[0].type_ == "paymentcard", (
        "Filter did not return funding source with the correct type"
    )
    verify_funding_account_response(result.data[0], {"token": "pc1"})
