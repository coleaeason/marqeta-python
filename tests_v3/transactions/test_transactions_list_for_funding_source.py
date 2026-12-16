"""Ported from tests/transactions/test_transactions_list_for_funding_source.py.

Tests the ``get_transactions_fundingsource_fundingsourcetoken`` endpoint.
"""

from tests_v3.transactions.helpers import list_body, transaction_body


def test_list_for_funding_source(api, client):
    """Tests the list for funding source endpoint."""

    fund_source_token = "fs1"
    auth_tokens = [f"auth_{i}" for i in range(10)]
    transactions = [transaction_body(token=token) for token in auth_tokens]

    api.queue(
        f"/transactions/fundingsource/{fund_source_token}",
        list_body(transactions),
    )

    result = client.get_transactions_fundingsource_fundingsourcetoken(
        funding_source_token=fund_source_token, count=10
    )

    for entry in result.data:
        assert entry.token in auth_tokens, "Unexpected authorization found"
