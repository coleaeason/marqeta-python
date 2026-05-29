"""Ported from tests/users/test_users_save.py.

The original test verified a ``CardHolderModel`` was returned from the update
endpoint. In the new client ``put_users_token`` is typed to return a
``CardHolderModel`` as well, so we assert the class name and the updated
values, mirroring the original ``verify_saved_user`` helper.
"""

import pytest

from tests_v3.conftest import APIError
from tests_v3.users.test_users_create import make_user_response


SAVED_USER_ATTRIBUTES = [
    "token",
    "active",
    "first_name",
    "last_name",
    "uses_parent_account",
    "corporate_card_holder",
    "metadata",
    "account_holder_group_token",
]


def verify_saved_user(response, verify):
    assert response.__class__.__name__ == "CardHolderModel", "Unexpected response found"

    for attribute in SAVED_USER_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )

    for attribute, expected in verify.items():
        if attribute == "ssn":
            expected = "___________"
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def saved_user_body(**overrides):
    body = {
        "token": "u1",
        "active": True,
        "first_name": "Mary",
        "last_name": "Shepard",
        "uses_parent_account": False,
        "corporate_card_holder": False,
        "metadata": {},
        "account_holder_group_token": "DEFAULT_AHG",
    }
    body.update(overrides)
    return body


def test_save(api, client):
    """Updates a user who exists."""

    api.queue("/users", make_user_response(token="u1"), status_code=201)
    user = client.post_users(data={})

    update_params = {"first_name": "Mary", "last_name": "Shepard"}

    api.queue(f"/users/{user.token}", saved_user_body(token=user.token))

    updated = client.put_users_token(token=user.token, data=update_params)

    verify_saved_user(updated, update_params)


def test_save_nonexist(api, client):
    """Tries to update a user who doesn't exist."""

    update_params = {"first_name": "Mary", "last_name": "Shepard"}

    api.queue_error("/users/does_not_exist", status_code=404)

    with pytest.raises(APIError):
        client.put_users_token(token="does_not_exist", data=update_params)
