"""Ported from tests/users/test_users_find.py."""

import pytest

from tests_v3.conftest import APIError
from tests_v3.users.test_users_create import make_user_response


def test_find_user_exists(api, client):
    """Retrieve an existing user."""

    created = make_user_response(token="abc123")
    api.queue("/users", created, status_code=201)

    user = client.post_users(data={})
    assert user.token is not None, "User token was not found"

    # The found user looks like the created one, minus the deposit account.
    found_body = {k: v for k, v in created.items() if k != "deposit_account"}
    api.queue(f"/users/{user.token}", found_body)

    found = client.get_users_token(token=user.token)

    assert found.token == user.token, "Correct user was not found"


def test_find_user_doesnt_exist(api, client):
    """Retrieve a user that does not exist."""

    api.queue_error("/users/does_not_exist", status_code=404)

    with pytest.raises(APIError):
        client.get_users_token(token="does_not_exist")
