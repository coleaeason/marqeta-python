"""Ported from tests/users/test_users_transitions_create.py.

Tests the ``post_usertransitions`` endpoint.
"""


USER_TRANSITION_ATTRIBUTES = [
    "token",
    "status",
    "reason_code",
    "channel",
    "created_time",
    "user_token",
]


def verify_user_transition(response, verify):
    for attribute in USER_TRANSITION_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def transition_body(**overrides):
    body = {
        "token": "transition_token",
        "status": "ACTIVE",
        "reason_code": "00",
        "reason": "Testing",
        "channel": "SYSTEM",
        "user_token": "u1",
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def base_request():
    return {
        "reason_code": "00",
        "reason": "Testing",
        "channel": "SYSTEM",
        "user_token": "u1",
    }


def _run_transition(api, client, status):
    request = base_request()
    request["status"] = status

    api.queue("/usertransitions", transition_body(**request))

    transition = client.post_usertransitions(data=request)

    verify_user_transition(transition, request)


def test_transitions_create_unverified(api, client):
    _run_transition(api, client, "UNVERIFIED")


def test_transitions_create_limited(api, client):
    _run_transition(api, client, "LIMITED")


def test_transitions_create_active(api, client):
    _run_transition(api, client, "ACTIVE")


def test_transitions_create_suspended(api, client):
    _run_transition(api, client, "SUSPENDED")


def test_transitions_create_closed(api, client):
    _run_transition(api, client, "CLOSED")
