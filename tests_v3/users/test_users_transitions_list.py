"""Ported from tests/users/test_users_transitions_list.py.

Tests the ``get_usertransitions_user_usertoken`` endpoint.
"""

from tests_v3.users.test_users_transitions_create import (
    transition_body,
    verify_user_transition,
)


def list_body(transitions):
    return {
        "count": len(transitions),
        "start_index": 0,
        "end_index": len(transitions) - 1 if transitions else 0,
        "is_more": False,
        "data": transitions,
    }


def user_created_transition():
    return {
        "status": "ACTIVE",
        "reason_code": "14",
        "reason": "CardHolder creation",
        "channel": "SYSTEM",
    }


def test_transitions_list_one(api, client):
    """Retrieve one transition."""

    created = user_created_transition()
    api.queue(
        "/usertransitions/user/u1",
        list_body([transition_body(token="t1", user_token="u1", **created)]),
    )

    result = client.get_usertransitions_user_usertoken(user_token="u1")

    assert len(result.data) == 1, "Transition list has incorrect number of entries"
    verify_user_transition(result.data[0], created)


def test_transitions_list_two(api, client):
    """Retrieve two transitions."""

    suspended = {
        "status": "SUSPENDED",
        "reason_code": "00",
        "reason": "They did bad things",
        "channel": "FRAUD",
        "user_token": "u1",
    }
    created = user_created_transition()

    api.queue(
        "/usertransitions/user/u1",
        list_body(
            [
                transition_body(token="t1", **suspended),
                transition_body(token="t2", user_token="u1", **created),
            ]
        ),
    )

    result = client.get_usertransitions_user_usertoken(user_token="u1")

    assert len(result.data) == 2, "Transition list has incorrect number of entries"

    by_status = {t.status: t for t in result.data}
    verify_user_transition(by_status["SUSPENDED"], suspended)
    verify_user_transition(by_status["ACTIVE"], created)
