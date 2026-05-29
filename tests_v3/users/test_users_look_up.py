"""Ported from tests/users/test_users_look_up.py.

Tests the ``post_users_lookup`` endpoint, which returns a
``UserCardHolderListResponse`` (``data`` items are ``CardHolderModel``).
"""


def list_body(users):
    return {
        "count": len(users),
        "start_index": 0,
        "end_index": len(users) - 1 if users else 0,
        "is_more": False,
        "data": users,
    }


def test_look_up_success_ssn(api, client):
    """Successful lookup by ssn (ssn is masked in the response)."""

    masked_ssn = "___________"
    api.queue("/users/lookup", list_body([{"token": "u1", "ssn": masked_ssn}]))

    result = client.post_users_lookup(data={"ssn": "123456789"})

    assert len(result.data) >= 1, "Look up returned no results"
    for item in result.data:
        assert item.ssn == masked_ssn, "Results contain incorrect search value"


def test_look_up_fail_ssn(api, client):
    """Unsuccessful lookup by ssn."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(data={"ssn": "abcdefghi"})

    assert len(result.data) == 0, "Look up returned the wrong number of results"


def test_look_up_success_dda(api, client):
    """Successful lookup by dda."""

    api.queue("/users/lookup", list_body([{"token": "user_token", "active": True}]))

    result = client.post_users_lookup(data={"dda": "1234567890"})

    assert len(result.data) >= 1, "Look up returned no results"
    for item in result.data:
        assert item.token == "user_token", "Results contain incorrect search value"


def test_look_up_fail_dda(api, client):
    """Unsuccessful lookup by dda."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(data={"dda": "search_123"})

    assert len(result.data) == 0, "Look up returned the wrong number of results"


def test_look_up_success_first_name(api, client):
    """Successful lookup by first name."""

    first_name = "John123"
    api.queue("/users/lookup", list_body([{"token": "u1", "first_name": first_name}]))

    result = client.post_users_lookup(data={"first_name": first_name})

    assert len(result.data) == 1, "Look up returned the wrong number of results"
    assert result.data[0].first_name == first_name, (
        "Results contain incorrect search value"
    )


def test_look_up_fail_first_name(api, client):
    """Failed lookup by first name."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(data={"first_name": "Fake first name"})

    assert len(result.data) == 0, "Look up returned the wrong number of results"


def test_look_up_success_last_name(api, client):
    """Successful lookup by last name."""

    last_name = "Smith123"
    api.queue("/users/lookup", list_body([{"token": "u1", "last_name": last_name}]))

    result = client.post_users_lookup(data={"last_name": last_name})

    assert len(result.data) == 1, "Look up returned the wrong number of results"
    assert result.data[0].last_name == last_name, (
        "Results contain incorrect search value"
    )


def test_look_up_fail_last_name(api, client):
    """Failed lookup by last name."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(data={"last_name": "Fake last name"})

    assert len(result.data) == 0, "Look up returned the wrong number of results"


def test_look_up_success_phone(api, client):
    """Successful lookup by phone."""

    phone = "5105551234"
    api.queue("/users/lookup", list_body([{"token": "u1", "phone": phone}]))

    result = client.post_users_lookup(data={"phone": phone})

    assert len(result.data) >= 1, "Look up returned no results"
    for item in result.data:
        assert item.phone == phone, "Results contain incorrect search value"


def test_look_up_fail_phone(api, client):
    """Failed lookup by phone."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(data={"phone": "Not a phone number"})

    assert len(result.data) == 0, "Look up returned the wrong number of results"


def test_look_up_success_email(api, client):
    """Successful lookup by email."""

    email = "mail0@marqeta.qe"
    api.queue("/users/lookup", list_body([{"token": "u1", "email": email}]))

    result = client.post_users_lookup(data={"email": email})

    assert len(result.data) == 1, "Look up returned the wrong number of results"
    assert result.data[0].email == email, "Results contain incorrect search value"


def test_look_up_fail_email(api, client):
    """Failed lookup by email."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(data={"email": "not an email"})

    assert len(result.data) == 0, "Look up returned the wrong number of results"


def test_look_up_success_two_parameters(api, client):
    """Successful lookup by two parameters."""

    email = "mail1@marqeta.qe"
    first_name = "John1"
    api.queue(
        "/users/lookup",
        list_body([{"token": "u1", "email": email, "first_name": first_name}]),
    )

    result = client.post_users_lookup(data={"email": email, "first_name": first_name})

    assert len(result.data) == 1, "Look up returned the wrong number of results"
    assert result.data[0].email == email, "Results contain incorrect search value"
    assert result.data[0].first_name == first_name, (
        "Results contain incorrect search value"
    )


def test_look_up_fail_two_parameters(api, client):
    """Failed lookup by two parameters."""

    api.queue("/users/lookup", list_body([]))

    result = client.post_users_lookup(
        data={"email": "fail2@marqeta.qe", "first_name": "Doctor"}
    )

    assert len(result.data) == 0, "Look up returned the wrong number of results"
