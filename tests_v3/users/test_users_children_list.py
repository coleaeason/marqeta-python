"""Ported from tests/users/test_users_children_list.py.

Tests the ``get_users_parenttoken_children`` endpoint, which returns a
``UserCardHolderListResponse``.
"""


def list_body(children):
    return {
        "count": len(children),
        "start_index": 0,
        "end_index": len(children) - 1 if children else 0,
        "is_more": False,
        "data": children,
    }


def test_children_list_one(api, client):
    """Retrieves one child."""

    parent_token = "parent_token"

    api.queue(
        f"/users/{parent_token}/children",
        list_body([{"token": "child_1", "active": True, "parent_token": parent_token}]),
    )

    result = client.get_users_parenttoken_children(parent_token=parent_token)

    assert len(result.data) == 1, "Incorrect number of children returned"
    assert result.data[0].token == "child_1", "Incorrect child found"


def test_children_list_two(api, client):
    """Retrieves two children."""

    parent_token = "parent_token"

    children = [
        {"token": "child_1", "active": True, "parent_token": parent_token},
        {"token": "child_2", "active": True, "parent_token": parent_token},
    ]
    api.queue(f"/users/{parent_token}/children", list_body(children))

    result = client.get_users_parenttoken_children(parent_token=parent_token)

    assert len(result.data) == 2, "Incorrect number of children returned"

    tokens = {child.token for child in result.data}
    assert tokens == {"child_1", "child_2"}, "Incorrect children found"


def test_children_list_none(api, client):
    """Retrieves no children."""

    parent_token = "parent_token"

    api.queue(f"/users/{parent_token}/children", list_body([]))

    result = client.get_users_parenttoken_children(parent_token=parent_token)

    assert len(result.data) == 0, "Incorrect number of children returned"
