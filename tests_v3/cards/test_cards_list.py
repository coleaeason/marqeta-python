"""Ported from tests/cards/test_cards_list.py.

Tests the ``get_cards`` endpoint (filtered by last_four).
"""

from tests_v3.cards.helpers import card_body, card_list_body


def test_card_list_positive(api, client):
    """Tests that the cards list endpoint can return results."""

    last_four = "1234"
    api.queue("/cards", card_list_body([card_body(last_four=last_four)]))

    result = client.get_cards(last_four=last_four)

    assert len(result.data) >= 1, "No cards were returned"
    for list_card in result.data:
        assert list_card.last_four == last_four, (
            "List contains card with incorrect last four"
        )


def test_card_list_negative(api, client):
    """Tests when there are no entries in the cards list."""

    api.queue("/cards", card_list_body([]))

    result = client.get_cards(last_four="AAAA")

    assert len(result.data) == 0, "List returned the wrong number of cards"


def test_card_list_limit(api, client):
    """Tests the limit parameter for the card list."""

    limit = 5
    cards = [card_body(token=f"card_{i}", last_four="1234") for i in range(limit)]
    api.queue("/cards", card_list_body(cards))

    result = client.get_cards(last_four="1234", count=limit)

    assert len(result.data) <= limit, "Page size limit was exceeded"
