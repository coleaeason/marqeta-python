"""Ported from tests/funding_sources/test_funding_sources_program_create.py.

Tests the ``post_fundingsources_program`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    program_body,
    verify_program_funding_source_response,
)


def test_program_create(api, client):
    """Creates a program funding source."""

    request = {"name": "qe_program"}
    api.queue(
        "/fundingsources/program", program_body(name="qe_program"), status_code=201
    )

    program = client.post_fundingsources_program(data=request)

    verify_program_funding_source_response(program, request)


def test_program_create_bad_request(api, client):
    """Tests error handling when the request is missing required fields."""

    api.queue_error("/fundingsources/program", status_code=400)

    with pytest.raises(APIError):
        client.post_fundingsources_program(data={})
