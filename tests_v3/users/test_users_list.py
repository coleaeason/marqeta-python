"""Ported from tests/users/test_users_list.py.

The original test created 20 users (sleeping a second between each so they
could be sorted by time) and then listed/sorted them against the live API.

In the new client ``get_users`` returns a ``UserCardHolderListResponse`` whose
``data`` items are ``CardHolderModel`` instances (the generated list item
type). The listing responses are mocked here: we assert the same
count/limit/ordering expectations against the data the API returns.
"""


CARD_HOLDER_LIST_ITEM_ATTRIBUTES = ["token", "active"]


def verify_list_user(user):
    for attribute in CARD_HOLDER_LIST_ITEM_ATTRIBUTES:
        assert getattr(user, attribute, None) is not None, (
            f"{attribute} is not defined"
        )


def list_body(users, *, is_more=False, start_index=0):
    return {
        "count": len(users),
        "start_index": start_index,
        "end_index": start_index + len(users) - 1 if users else 0,
        "is_more": is_more,
        "data": users,
    }


def make_list_users(n):
    return [{"token": f"user_{i}", "active": True} for i in range(n)]


def test_users_list_noargs(api, client):
    """Gets users with no arguments."""

    num_users = 20
    users = make_list_users(num_users)
    api.queue("/users", list_body(users))

    result = client.get_users()

    assert len(result.data) >= num_users, (
        "List returned fewer users than are known to exist"
    )

    for user in result.data:
        verify_list_user(user)


def test_users_list_count(api, client):
    """Gets users with an upper limit to the number returned."""

    limit = 5
    users = make_list_users(limit)
    api.queue("/users", list_body(users))

    result = client.get_users(count=limit)

    assert len(result.data) == limit, (
        "List did not return the expected number of users"
    )

    for user in result.data:
        verify_list_user(user)


def test_users_list_sort_last_modified_reverse(api, client):
    """Gets users sorted from newest to oldest (newest token first)."""

    # The API returns the data already sorted; tokens here are pre-ordered to
    # represent a newest-to-oldest ordering.
    users = [{"token": f"user_{9 - i}", "active": True} for i in range(10)]
    api.queue("/users", list_body(users))

    result = client.get_users(count=10, sort_by="-lastModifiedTime")

    tokens = [u.token for u in result.data]
    for user in result.data:
        verify_list_user(user)

    assert tokens == sorted(tokens, reverse=True), "List was not sorted correctly"


def test_users_list_sort_last_modified(api, client):
    """Gets users sorted from oldest to newest (oldest token first)."""

    users = [{"token": f"user_{i}", "active": True} for i in range(10)]
    api.queue("/users", list_body(users))

    result = client.get_users(count=10, sort_by="lastModifiedTime")

    tokens = [u.token for u in result.data]
    for user in result.data:
        verify_list_user(user)

    assert tokens == sorted(tokens), "List was not sorted correctly"
