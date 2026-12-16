"""Ported from tests/transactions/test_transactions_stream.py.

The deprecated client exposed a ``transactions.stream`` generator that paged
through transactions. The new client returns pages from ``get_transactions``;
this test iterates over the returned data and asserts the same invariants the
original stream test checked (no consecutive duplicate tokens, at least one
record returned).
"""

from tests_v3.transactions.helpers import list_body, transaction_body


def test_transactions_stream(api, client):
    """Tests streaming over transactions."""

    transactions = [transaction_body(token=f"txn_{i}") for i in range(20)]
    api.queue("/transactions", list_body(transactions))

    result = client.get_transactions(state="ALL")

    record_limit = 10
    transaction_num = 0
    last_token = None

    for transaction in result.data:
        transaction_num += 1
        assert last_token != transaction.token, (
            f"Transaction {transaction_num} is the same as the previous transaction"
        )
        last_token = transaction.token
        if transaction_num >= record_limit:
            break

    assert transaction_num > 0, "Stream did not return any transactions"
