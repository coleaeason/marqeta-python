"""Ported from tests/transactions/test_transactions_find.py.

Tests the ``get_transactions_token`` endpoint.
"""

from tests_v3.transactions.helpers import transaction_body, verify_transaction_model


def test_transactions_find(api, client):
    """Tests finding a transaction."""

    transaction_token = "txn_1"
    api.queue(
        f"/transactions/{transaction_token}",
        transaction_body(
            token=transaction_token,
            type="authorization",
            user_token="u1",
            acting_user_token="u1",
            card_token="card1",
            request_amount=100.0,
            amount=100.0,
        ),
    )

    found = client.get_transactions_token(token=transaction_token)

    verify = {
        "type": "authorization",
        "user_token": "u1",
        "acting_user_token": "u1",
        "card_token": "card1",
        "request_amount": 100.0,
        "amount": 100.0,
    }

    verify_transaction_model(found, verify)
