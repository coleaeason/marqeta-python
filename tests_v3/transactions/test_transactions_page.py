"""Ported from tests/transactions/test_transactions_page.py.

The deprecated client exposed a ``transactions.page`` helper that returned the
raw page envelope (count/start_index/end_index/is_more/data). The new client's
``get_transactions`` returns the same envelope as a
``TransactionModelListResponse``, so we assert the same page invariants here.
"""

from tests_v3.transactions.helpers import list_body, transaction_body


def verify_transaction_page(page, start, count, more):
    if more:
        assert page.count == count, "Count has unexpected value"
    else:
        assert page.count <= count, "Count has unexpected value"

    assert page.start_index == start, "Start index has unexpected value"
    assert page.end_index == start + count - 1, "End index has unexpected value"
    assert page.is_more == more, "Is more has unexpected value"

    if page.is_more:
        assert len(page.data) == count, "Unexpected number of page records found"
    else:
        assert len(page.data) <= count, "Unexpected number of page records found"

    for record in page.data:
        assert record.__class__.__name__ == "TransactionModel", (
            "Invalid model found in response"
        )


def page_body(start_index, count):
    transactions = [
        transaction_body(token=f"txn_{start_index + i}") for i in range(count)
    ]
    return list_body(transactions, is_more=True, start_index=start_index, count=count)


def test_transactions_page_one(api, client):
    """Tests retrieving the first page of transactions."""

    start_index = 0
    count = 5
    api.queue("/transactions", page_body(start_index, count))

    page = client.get_transactions(start_index=start_index, count=count, state="ALL")

    verify_transaction_page(page, start_index, count, True)


def test_transactions_page_two(api, client):
    """Tests retrieving the second page of transactions."""

    start_index = 5
    count = 5
    api.queue("/transactions", page_body(start_index, count))

    page = client.get_transactions(start_index=start_index, count=count, state="ALL")

    verify_transaction_page(page, start_index, count, True)
