"""Ported from tests/funding_sources/test_funding_sources_program_gateway_find.py.

Tests the ``get_fundingsources_programgateway_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    gateway_body,
    gateway_request,
    verify_gateway_response,
)


def test_program_gateway_find_success(api, client):
    """Finds the program gateway it is searching for."""

    request = gateway_request()
    api.queue(
        "/fundingsources/programgateway",
        gateway_body(token="g1", name=request["name"], url=request["url"]),
        status_code=201,
    )
    source = client.post_fundingsources_programgateway(data=request)

    api.queue(
        f"/fundingsources/programgateway/{source.token}",
        gateway_body(token=source.token, name=source.name, url=source.url),
    )

    found = client.get_fundingsources_programgateway_token(token=source.token)

    verify_gateway_response(found, {"token": source.token})


def test_program_gateway_find_fail(api, client):
    """Tests behavior when program gateway can not be found."""

    api.queue_error(
        "/fundingsources/programgateway/not_a_program_gateway_token", status_code=404
    )

    with pytest.raises(APIError):
        client.get_fundingsources_programgateway_token(
            token="not_a_program_gateway_token"
        )
