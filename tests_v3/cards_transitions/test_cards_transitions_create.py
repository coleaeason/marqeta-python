"""Ported from tests/cards_transitions/test_cards_transitions_create.py.

Tests the ``post_cardtransitions`` endpoint, which returns a
``CardTransitionResponse``.
"""


CARD_TRANSITION_EXPECTED_ATTRIBUTES = [
    "token",
    "card_token",
    "channel",
    "state",
    "fulfillment_status",
    "expiration",
    "pin_is_set",
]


def verify_card_transition_response(response, verify):
    for attribute in CARD_TRANSITION_EXPECTED_ATTRIBUTES:
        assert getattr(response, attribute, None) is not None, (
            f"{attribute} is not defined"
        )
    for attribute, expected in verify.items():
        # Skip nested/structural keys that aren't simple scalar attributes.
        if attribute in ("validations", "user", "card"):
            continue
        assert getattr(response, attribute) == expected, (
            f"{attribute} does not match the expected value"
        )


def transition_body(card_token, state, channel="API", **overrides):
    body = {
        "token": "card_transition_token",
        "card_token": card_token,
        "card_product_token": "cp1",
        "user_token": "u1",
        "channel": channel,
        "state": state,
        "type_": "state.activated",
        "fulfillment_status": "ISSUED",
        "expiration": "0525",
        "expiration_time": "2025-05-31T00:00:00Z",
        "barcode": "123456789",
        "last_four": "1234",
        "pan": "111111______1234",
        "pin_is_set": False,
        "created_time": "2021-01-01T00:00:00Z",
    }
    body.update(overrides)
    return body


def _run(api, client, card_token, state):
    request = {"card_token": card_token, "channel": "API", "state": state}

    api.queue("/cardtransitions", transition_body(card_token, state))

    transition = client.post_cardtransitions(data=request)

    verify_card_transition_response(
        transition, {"card_token": card_token, "channel": "API"}
    )


def test_transition_create_api_active(api, client):
    """Tests transition to ACTIVE state."""

    _run(api, client, "card1", "ACTIVE")


def test_transition_create_api_suspended(api, client):
    """Tests transition to SUSPENDED state."""

    # Activate the card first.
    api.queue("/cardtransitions", transition_body("card1", "ACTIVE"))
    client.post_cardtransitions(
        data={"card_token": "card1", "channel": "API", "state": "ACTIVE"}
    )

    _run(api, client, "card1", "SUSPENDED")


def test_transition_create_api_terminated(api, client):
    """Tests transition to TERMINATED state."""

    _run(api, client, "card1", "TERMINATED")
