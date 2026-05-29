"""Ported from tests/funding_sources/test_funding_sources_program_gateway_save.py.

Tests the ``put_fundingsources_programgateway_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    gateway_body,
    gateway_request,
    verify_gateway_response,
)


def _create_gateway(api, client):
    request = gateway_request()
    api.queue(
        "/fundingsources/programgateway",
        gateway_body(token="g1", name=request["name"], url=request["url"]),
        status_code=201,
    )
    source = client.post_fundingsources_programgateway(data=request)
    return source, request


def test_program_gateway_save_success(api, client):
    """Successfully updates a program gateway."""

    source, request = _create_gateway(api, client)
    request["url"] = "https://qe_updated.marqeta.com"

    api.queue(
        f"/fundingsources/programgateway/{source.token}",
        gateway_body(token=source.token, name=request["name"], url=request["url"]),
    )

    updated = client.put_fundingsources_programgateway_token(
        token=source.token, data=request
    )

    verify_gateway_response(updated, {"url": request["url"], "name": request["name"]})


def test_program_gateway_save_empty_request(api, client):
    """Checks behavior when the update request is empty."""

    source, request = _create_gateway(api, client)

    api.queue(
        f"/fundingsources/programgateway/{source.token}",
        gateway_body(token=source.token, name=request["name"], url=request["url"]),
    )

    updated = client.put_fundingsources_programgateway_token(
        token=source.token, data={}
    )

    verify_gateway_response(updated, {"name": request["name"], "url": request["url"]})


def test_program_gateway_save_unknown_gateway(api, client):
    """Checks behavior when the program gateway can not be found."""

    api.queue_error(
        "/fundingsources/programgateway/not_a_program_gateway_token", status_code=404
    )

    with pytest.raises(APIError):
        client.put_fundingsources_programgateway_token(
            token="not_a_program_gateway_token", data={}
        )
