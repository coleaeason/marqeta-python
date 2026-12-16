"""Ported from tests/transactions/test_transactions_list.py.

Tests the ``get_transactions`` endpoint.
"""

from tests_v3.transactions.helpers import list_body, transaction_body


def test_transactions_list_no_args(api, client):
    """Tests the transactions list with no arguments."""

    transactions = [transaction_body(token=f"txn_{i}") for i in range(10)]
    api.queue("/transactions", list_body(transactions))

    result = client.get_transactions()

    assert len(result.data) >= 1, "No transactions found"


def test_transactions_list_filter_state(api, client):
    """Tests the transactions list filtered by state."""

    transactions = [
        transaction_body(token=f"txn_{i}", state="DECLINED") for i in range(5)
    ]
    api.queue("/transactions", list_body(transactions))

    result = client.get_transactions(state="DECLINED")

    assert len(result.data) >= 1, "No transactions found"
    for transaction in result.data:
        assert transaction.state == "DECLINED", (
            "Transaction does not have the correct state"
        )
