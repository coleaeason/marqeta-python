"""Ported from tests/users/test_users_notes_create.py.

Tests the ``post_users_token_notes`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.helpers import verify_user_note


def note_body(**overrides):
    body = {
        "token": "note_token",
        "description": "B Sharp",
        "created_by": "Piano Man",
        "private": False,
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def get_note_request():
    return {"description": "B Sharp", "created_by": "Piano Man"}


def test_notes_create_user_exists(api, client):
    """Create a note for an existing user."""

    request = get_note_request()
    api.queue("/users/u1/notes", note_body(**request))

    note = client.post_users_token_notes(token="u1", data=request)

    verify_user_note(note, request)


def test_notes_create_user_does_not_exist(api, client):
    """Create a note for a user who doesn't exist."""

    api.queue_error("/users/does_not_exist/notes", status_code=404)

    with pytest.raises(APIError):
        client.post_users_token_notes(token="does_not_exist", data=get_note_request())


def test_notes_create_missing_all(api, client):
    """Create a note missing all the required fields."""

    api.queue_error("/users/u1/notes", status_code=400)

    with pytest.raises(APIError):
        client.post_users_token_notes(token="u1", data={})


def test_notes_create_missing_description(api, client):
    """Create a note missing the description field."""

    api.queue_error("/users/u1/notes", status_code=400)

    with pytest.raises(APIError):
        client.post_users_token_notes(token="u1", data={"created_by": "Piano Man"})


def test_notes_create_missing_created_by(api, client):
    """Create a note missing the created_by field."""

    api.queue_error("/users/u1/notes", status_code=400)

    with pytest.raises(APIError):
        client.post_users_token_notes(token="u1", data={"description": "B Sharp"})


def test_notes_create_with_user_role(api, client):
    """Create a note with a user role."""

    request = {
        "description": "B Sharp",
        "created_by": "Piano Man",
        "created_by_user_role": "USER",
    }
    api.queue("/users/u1/notes", note_body(**request))

    note = client.post_users_token_notes(token="u1", data=request)

    verify_user_note(note, request)
