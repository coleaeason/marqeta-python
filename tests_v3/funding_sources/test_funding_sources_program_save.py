"""Ported from tests/funding_sources/test_funding_sources_program_save.py.

Tests the ``put_fundingsources_program_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.funding_sources.helpers import (
    program_body,
    verify_program_funding_source_response,
)


def _create_program(api, client, name="qe_program"):
    api.queue(
        "/fundingsources/program", program_body(token="p1", name=name), status_code=201
    )
    return client.post_fundingsources_program(data={"name": name})


def test_program_save_name(api, client):
    """Changes the name of a program."""

    program = _create_program(api, client)
    change_request = {"name": "changed_qe_program"}

    api.queue(
        f"/fundingsources/program/{program.token}",
        program_body(token=program.token, name="changed_qe_program"),
    )

    updated = client.put_fundingsources_program_token(
        token=program.token, data=change_request
    )

    verify_program_funding_source_response(updated, change_request)


def test_program_save_active(api, client):
    """Deactivates a program."""

    program = _create_program(api, client)
    change_request = {"active": False}

    api.queue(
        f"/fundingsources/program/{program.token}",
        program_body(token=program.token, active=False),
    )

    updated = client.put_fundingsources_program_token(
        token=program.token, data=change_request
    )

    verify_program_funding_source_response(updated, change_request)


def test_program_save_both(api, client):
    """Changes the name of a program and deactivates it."""

    program = _create_program(api, client)
    change_request = {"name": "deactivated_qe_program", "active": False}

    api.queue(
        f"/fundingsources/program/{program.token}",
        program_body(token=program.token, name="deactivated_qe_program", active=False),
    )

    updated = client.put_fundingsources_program_token(
        token=program.token, data=change_request
    )

    verify_program_funding_source_response(updated, change_request)


def test_program_save_empty(api, client):
    """Updates a program with an empty record."""

    program = _create_program(api, client)

    api.queue(
        f"/fundingsources/program/{program.token}",
        program_body(token=program.token, name=program.name, active=True),
    )

    updated = client.put_fundingsources_program_token(token=program.token, data={})

    verify_program_funding_source_response(updated, {"token": program.token})


def test_program_save_unknown_program(api, client):
    """Verifies behavior when program is unknown."""

    api.queue_error("/fundingsources/program/not_a_program_token", status_code=404)

    with pytest.raises(APIError):
        client.put_fundingsources_program_token(token="not_a_program_token", data={})
