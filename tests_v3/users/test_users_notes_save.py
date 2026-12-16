"""Ported from tests/users/test_users_notes_save.py.

Tests the ``put_users_token_notes_notestoken`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.helpers import verify_user_note
from tests_v3.users.test_users_notes_create import note_body


def test_notes_save(api, client):
    """Update a note."""

    create_request = {
        "description": "B Sharp",
        "created_by": "Piano Man",
        "created_by_user_role": "USER",
    }
    api.queue("/users/u1/notes", note_body(token="note_token", **create_request))
    note = client.post_users_token_notes(token="u1", data=create_request)

    updated_note_request = {"description": "A Flat"}
    api.queue(
        f"/users/u1/notes/{note.token}",
        note_body(token=note.token, description="A Flat", created_by="Piano Man"),
    )

    updated_note = client.put_users_token_notes_notestoken(
        token="u1", notes_token=note.token, data=updated_note_request
    )

    verify_user_note(updated_note, updated_note_request)


def test_notes_save_no_info(api, client):
    """Update a note with no information."""

    create_request = {
        "description": "B Sharp",
        "created_by": "Piano Man",
        "created_by_user_role": "USER",
    }
    api.queue("/users/u1/notes", note_body(token="note_token", **create_request))
    note = client.post_users_token_notes(token="u1", data=create_request)

    api.queue_error(f"/users/u1/notes/{note.token}", status_code=400)

    with pytest.raises(APIError):
        client.put_users_token_notes_notestoken(
            token="u1", notes_token=note.token, data={}
        )
