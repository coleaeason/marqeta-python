"""Ported from tests/users/test_users_notes_list.py.

Tests the ``get_users_token_notes`` endpoint.
"""

from tests_v3.helpers import verify_user_note
from tests_v3.users.test_users_notes_create import note_body


def list_body(notes):
    return {
        "count": len(notes),
        "start_index": 0,
        "end_index": len(notes) - 1 if notes else 0,
        "is_more": False,
        "data": notes,
    }


def test_notes_list_1(api, client):
    """Retrieve 1 note."""

    note_request = {
        "description": "B Sharp",
        "created_by": "Piano Man",
        "created_by_user_role": "USER",
    }
    api.queue("/users/u1/notes", list_body([note_body(**note_request)]))

    result = client.get_users_token_notes(token="u1")

    assert len(result.data) == 1, "Notes list has incorrect number of entries"
    verify_user_note(result.data[0], note_request)


def test_notes_list_2(api, client):
    """Retrieve 2 notes."""

    first_note = {
        "description": "B Sharp",
        "created_by": "Piano Man",
        "created_by_user_role": "USER",
    }
    second_note = {
        "description": "C Flat",
        "created_by": "Two Dimensional",
        "created_by_user_role": "ADMIN",
    }
    api.queue(
        "/users/u1/notes",
        list_body(
            [
                note_body(token="note_1", **first_note),
                note_body(token="note_2", **second_note),
            ]
        ),
    )

    result = client.get_users_token_notes(token="u1")

    assert len(result.data) == 2, "Notes list has incorrect number of entries"

    by_description = {note.description: note for note in result.data}
    verify_user_note(by_description[first_note["description"]], first_note)
    verify_user_note(by_description[second_note["description"]], second_note)


def test_notes_list_0(api, client):
    """Retrieve 0 notes."""

    api.queue("/users/u1/notes", list_body([]))

    result = client.get_users_token_notes(token="u1")

    assert len(result.data) == 0, "Notes list has incorrect number of entries"
