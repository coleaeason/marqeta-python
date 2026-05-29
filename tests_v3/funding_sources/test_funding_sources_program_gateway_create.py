"""Ported from tests/funding_sources/test_funding_sources_program_gateway_create.py.

Tests the ``post_fundingsources_programgateway`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    gateway_body,
    gateway_request,
    verify_gateway_response,
)


def test_program_gateway_create_success(api, client):
    """Creates a program gateway funding source."""

    request = gateway_request()
    api.queue(
        "/fundingsources/programgateway",
        gateway_body(name=request["name"], url=request["url"]),
        status_code=201,
    )

    source = client.post_fundingsources_programgateway(data=request)

    verify_gateway_response(source, {"name": request["name"], "url": request["url"]})


def test_program_gateway_create_fail(api, client):
    """Tests behavior when funding request is bad."""

    api.queue_error("/fundingsources/programgateway", status_code=400)

    with pytest.raises(APIError):
        client.post_fundingsources_programgateway(data={})
