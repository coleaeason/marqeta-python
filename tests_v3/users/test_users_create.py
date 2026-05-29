"""Ported from tests/users/test_users_create.py.

Tests for creating users via the new client's ``post_users`` endpoint.
"""

from tests_v3.helpers import verify_user


DEFAULTS = {
    "active": True,
    "uses_parent_account": False,
    "corporate_card_holder": False,
    "metadata": {},
    "account_holder_group_token": "DEFAULT_AHG",
    "status": "ACTIVE",
}


def make_user_response(**overrides):
    """Builds a UserCardHolderResponse-shaped dict with sensible defaults."""

    body = {
        "token": "user_token",
        "active": True,
        "uses_parent_account": False,
        "corporate_card_holder": False,
        "created_time": "2021-01-01T00:00:00Z",
        "last_modified_time": "2021-01-01T00:00:00Z",
        "metadata": {},
        "account_holder_group_token": "DEFAULT_AHG",
        "status": "ACTIVE",
        "deposit_account": {"account_number": "1111"},
    }
    body.update(overrides)
    return body


def add_default_user_values(user_values):
    return {**DEFAULTS, **user_values}


def test_create_empty_arg(api, client):
    """Invokes create with an empty object."""

    api.queue("/users", make_user_response(), status_code=201)

    user = client.post_users(data={})

    verify_user(user, add_default_user_values({}))


def test_create_no_arg(api, client):
    """Invokes create without an explicit body."""

    api.queue("/users", make_user_response(), status_code=201)

    user = client.post_users(data={})

    verify_user(user, add_default_user_values({}))


def test_create_with_args(api, client):
    """Invokes create with defined arguments."""

    user_args = {"first_name": "Bob", "last_name": "Builder", "ssn": "123456789"}

    api.queue(
        "/users",
        make_user_response(first_name="Bob", last_name="Builder", ssn="___________"),
        status_code=201,
    )

    user = client.post_users(data=user_args)

    verify_user(user, user_args)


def test_create_child_user(api, client):
    """Creates a child user."""

    api.queue("/users", make_user_response(token="parent_token"), status_code=201)

    parent = client.post_users(data={})
    parent_token = parent.token

    assert parent_token is not None, "Could not get token from parent user"

    user_args = {"parent_token": parent_token, "uses_parent_account": True}

    api.queue(
        "/users",
        make_user_response(
            token="child_token",
            parent_token=parent_token,
            uses_parent_account=True,
        ),
        status_code=201,
    )

    child = client.post_users(data=user_args)

    verify_user(child, user_args)


def test_create_user_passport_expiration_date_formats(api, client):
    """Creates users using a passport_expiration_date value."""

    time = "2030-01-01"
    user_args = {"passport_expiration_date": time}

    api.queue(
        "/users",
        make_user_response(passport_expiration_date=time),
        status_code=201,
    )

    user = client.post_users(data=user_args)

    verify_user(user, user_args)


def test_create_user_id_card_expiration_date_formats(api, client):
    """Creates users using an id_card_expiration_date value."""

    time = "2030-01-01"
    user_args = {"id_card_expiration_date": time}

    api.queue(
        "/users",
        make_user_response(id_card_expiration_date=time),
        status_code=201,
    )

    user = client.post_users(data=user_args)

    verify_user(user, user_args)
