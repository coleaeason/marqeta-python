"""Ported from tests/test_collections.py.

The deprecated client had a generic ``Collection`` abstraction providing
``stream``/``list``/``create``/``find``/``save`` over an endpoint. The new
generated client does not have that abstraction; each endpoint is its own
function. These tests port the original intent using the users endpoints,
which exercise the same create/find/save/list/stream behaviors.
"""

from tests_v3.users.test_users_create import make_user_response


def list_body(users, *, is_more=False, start_index=0, count=None):
    actual_count = count if count is not None else len(users)
    return {
        "count": actual_count,
        "start_index": start_index,
        "end_index": start_index + actual_count - 1 if actual_count else 0,
        "is_more": is_more,
        "data": users,
    }


def test_stream(api, client):
    """Streaming over a list endpoint yields each record (sort_by changes order)."""

    users = [{"token": f"test_token_{i}", "active": True} for i in range(5)]
    api.queue("/users", list_body(users, is_more=False, count=5))

    result = client.get_users()
    user_stream = list(result.data)

    assert len(user_stream) == 5

    # A different sort order returns a different ordering of the same records.
    sorted_users = list(reversed(users))
    api.queue("/users", list_body(sorted_users, is_more=False, count=5))
    result_sorted = client.get_users(sort_by="email")
    user_stream_sort_by = list(result_sorted.data)

    assert len(user_stream_sort_by) == 5
    assert [u.token for u in user_stream] != [u.token for u in user_stream_sort_by]
    # The first record's token matches the value the API returned.
    assert user_stream[0].token == "test_token_0"


def test_list(api, client):
    """Listing returns the number of records the API reports."""

    users = [{"token": "test_token", "active": True}, {"token": "t2", "active": True}]
    api.queue("/users", list_body(users))

    result = client.get_users()

    assert len(result.data) == 2


def test_create(api, client):
    """Creating returns the created resource."""

    api.queue("/users", make_user_response(first_name="test_name"), status_code=201)

    created_user = client.post_users(data={"first_name": "test_name"})

    assert created_user.first_name == "test_name"


def test_find(api, client):
    """Finding returns the requested resource."""

    api.queue("/users/token", make_user_response(token="token", first_name="test_name"))

    user = client.get_users_token(token="token")

    assert user.first_name == "test_name"


def test_save(api, client):
    """Saving returns the updated resource."""

    api.queue(
        "/users/token",
        make_user_response(token="token", first_name="test_name_changed"),
    )

    updated_user = client.put_users_token(
        token="token", data={"first_name": "test_name_changed"}
    )

    assert updated_user.first_name == "test_name_changed"
