"""Ported from tests/cards/test_card_list_for_user.py.

Tests the ``get_cards_user_token`` endpoint.
"""

from tests_v3.cards.helpers import card_body, card_list_body


def test_user_one_card(api, client):
    """Tests list when user has one card."""

    user_token = "u1"
    api.queue(
        "/cards", card_body(token="card1", user_token=user_token), status_code=201
    )
    card = client.post_cards(
        data={"card_product_token": "cp1", "user_token": user_token}
    )

    api.queue(
        f"/cards/user/{user_token}",
        card_list_body([card_body(token=card.token, user_token=user_token)]),
    )

    result = client.get_cards_user_token(token=user_token)

    assert len(result.data) == 1, "Incorrect number of cards returned"
    assert result.data[0].token == card.token, "Incorrect card seen in list"


def test_user_two_cards(api, client):
    """Tests list when user has multiple cards."""

    user_token = "u1"

    api.queue(
        "/cards", card_body(token="card1", user_token=user_token), status_code=201
    )
    card_one = client.post_cards(
        data={"card_product_token": "cp1", "user_token": user_token}
    )
    api.queue(
        "/cards", card_body(token="card2", user_token=user_token), status_code=201
    )
    card_two = client.post_cards(
        data={"card_product_token": "cp1", "user_token": user_token}
    )

    api.queue(
        f"/cards/user/{user_token}",
        card_list_body(
            [
                card_body(token=card_one.token, user_token=user_token),
                card_body(token=card_two.token, user_token=user_token),
            ]
        ),
    )

    result = client.get_cards_user_token(token=user_token)

    assert len(result.data) == 2, "Incorrect number of cards returned"
    tokens = {c.token for c in result.data}
    assert tokens == {card_one.token, card_two.token}, "Incorrect card seen in list"


def test_user_zero_cards(api, client):
    """Tests list when user has zero cards."""

    user_token = "u1"
    api.queue(f"/cards/user/{user_token}", card_list_body([]))

    result = client.get_cards_user_token(token=user_token)

    assert len(result.data) == 0, "Incorrect number of cards returned"
