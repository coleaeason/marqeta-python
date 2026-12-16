"""Ported from tests/cards_transitions/test_cards_transitions_list.py.

Tests the ``get_cardtransitions_card_token`` endpoint.
"""

from tests_v3.cards_transitions.test_cards_transitions_create import transition_body


def list_body(transitions):
    return {
        "count": len(transitions),
        "start_index": 0,
        "end_index": len(transitions) - 1 if transitions else 0,
        "is_more": False,
        "data": transitions,
    }


def test_transitions_list_new(api, client):
    """Lists the transitions for a new card."""

    card_token = "card1"
    api.queue(
        f"/cardtransitions/card/{card_token}",
        list_body([transition_body(card_token, "UNACTIVATED")]),
    )

    result = client.get_cardtransitions_card_token(token=card_token)

    assert result.data is not None, "Transitions list is None"
    assert len(result.data) == 1, "Transitions list has incorrect number of entries"
    assert result.data[0].state == "UNACTIVATED", "State does not match expected value"


def test_transitions_list_two(api, client):
    """Lists the transitions for a card with two transitions."""

    card_token = "card1"
    api.queue(
        f"/cardtransitions/card/{card_token}",
        list_body(
            [
                transition_body(card_token, "UNACTIVATED", token="t1"),
                transition_body(card_token, "ACTIVE", token="t2"),
            ]
        ),
    )

    result = client.get_cardtransitions_card_token(token=card_token)

    assert result.data is not None, "Transitions list is None"
    assert len(result.data) == 2, "Transitions list has incorrect number of entries"

    states = {t.state for t in result.data}
    assert states == {"UNACTIVATED", "ACTIVE"}, "Transition has an unexpected state"
