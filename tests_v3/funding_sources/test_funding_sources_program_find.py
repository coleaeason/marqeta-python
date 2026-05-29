"""Ported from tests/funding_sources/test_funding_sources_program_find.py.

Tests the ``get_fundingsources_program_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    program_body,
    verify_program_funding_source_response,
)


def test_program_find(api, client):
    """Tests searching for a program."""

    api.queue("/fundingsources/program", program_body(token="p1"), status_code=201)
    program = client.post_fundingsources_program(data={"name": "qe_program"})

    api.queue(
        f"/fundingsources/program/{program.token}",
        program_body(token=program.token, name=program.name),
    )

    found = client.get_fundingsources_program_token(token=program.token)

    verify_program_funding_source_response(found, {"token": program.token})


def test_program_find_unknown_program(api, client):
    """Tests looking for a program that doesn't exist."""

    api.queue_error("/fundingsources/program/not_a_program_token", status_code=404)

    with pytest.raises(APIError):
        client.get_fundingsources_program_token(token="not_a_program_token")
