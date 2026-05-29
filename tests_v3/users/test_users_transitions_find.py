"""Ported from tests/users/test_users_transitions_find.py.

Tests the ``get_usertransitions_token`` endpoint.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.users.test_users_transitions_create import (
    transition_body,
    verify_user_transition,
)


def test_transitions_find_exists(api, client):
    """Find a user transition that exists."""

    transition_data = {
        "status": "UNVERIFIED",
        "reason_code": "00",
        "reason": "Testing",
        "channel": "SYSTEM",
        "user_token": "u1",
    }
    api.queue("/usertransitions", transition_body(token="t1", **transition_data))
    transition = client.post_usertransitions(data=transition_data)

    api.queue(
        f"/usertransitions/{transition.token}",
        transition_body(token=transition.token, **transition_data),
    )

    found = client.get_usertransitions_token(token=transition.token)

    verify_user_transition(found, transition_data)


def test_transitions_find_does_not_exist(api, client):
    """Look for a user transition that does not exist."""

    api.queue_error("/usertransitions/does_not_exist", status_code=404)

    with pytest.raises(APIError):
        client.get_usertransitions_token(token="does_not_exist")
