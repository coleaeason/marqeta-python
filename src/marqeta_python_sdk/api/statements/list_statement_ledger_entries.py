from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ledger_entry import LedgerEntry
from ...models.list_statement_ledger_entries_expand_item import ListStatementLedgerEntriesExpandItem
from ...models.list_statement_ledger_entries_sort_by import ListStatementLedgerEntriesSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    statement_summary_token: str,
    *,
    expand: list[ListStatementLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListStatementLedgerEntriesSortBy | Unset = ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_expand: list[str] | Unset = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item = expand_item_data.value
            json_expand.append(expand_item)

    params["expand"] = json_expand

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/statements/{statement_summary_token}/ledgerentries".format(
            account_token=quote(str(account_token), safe=""),
            statement_summary_token=quote(str(statement_summary_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | list[LedgerEntry]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = LedgerEntry.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | list[LedgerEntry]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    expand: list[ListStatementLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListStatementLedgerEntriesSortBy | Unset = ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME,
) -> Response[Error | list[LedgerEntry]]:
    """List account statement ledger entries

     [IMPORTANT]
    This feature is being deprecated and replaced by statement journal entries.
    To list statement journal entries, see <</core-api/credit-account-journal-
    entries#listStatementJournalEntries, List account statement journal entries>>.

    Retrieve an array of ledger entries on a credit account's statement summary.

    This endpoint supports <</core-api/sorting-and-pagination, sorting>>.

    Args:
        account_token (str):
        statement_summary_token (str):
        expand (list[ListStatementLedgerEntriesExpandItem] | Unset):
        sort_by (ListStatementLedgerEntriesSortBy | Unset):  Default:
            ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[LedgerEntry]]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        expand=expand,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    expand: list[ListStatementLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListStatementLedgerEntriesSortBy | Unset = ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME,
) -> Error | list[LedgerEntry] | None:
    """List account statement ledger entries

     [IMPORTANT]
    This feature is being deprecated and replaced by statement journal entries.
    To list statement journal entries, see <</core-api/credit-account-journal-
    entries#listStatementJournalEntries, List account statement journal entries>>.

    Retrieve an array of ledger entries on a credit account's statement summary.

    This endpoint supports <</core-api/sorting-and-pagination, sorting>>.

    Args:
        account_token (str):
        statement_summary_token (str):
        expand (list[ListStatementLedgerEntriesExpandItem] | Unset):
        sort_by (ListStatementLedgerEntriesSortBy | Unset):  Default:
            ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[LedgerEntry]
    """

    return sync_detailed(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        client=client,
        expand=expand,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    expand: list[ListStatementLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListStatementLedgerEntriesSortBy | Unset = ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME,
) -> Response[Error | list[LedgerEntry]]:
    """List account statement ledger entries

     [IMPORTANT]
    This feature is being deprecated and replaced by statement journal entries.
    To list statement journal entries, see <</core-api/credit-account-journal-
    entries#listStatementJournalEntries, List account statement journal entries>>.

    Retrieve an array of ledger entries on a credit account's statement summary.

    This endpoint supports <</core-api/sorting-and-pagination, sorting>>.

    Args:
        account_token (str):
        statement_summary_token (str):
        expand (list[ListStatementLedgerEntriesExpandItem] | Unset):
        sort_by (ListStatementLedgerEntriesSortBy | Unset):  Default:
            ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[LedgerEntry]]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        expand=expand,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    expand: list[ListStatementLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListStatementLedgerEntriesSortBy | Unset = ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME,
) -> Error | list[LedgerEntry] | None:
    """List account statement ledger entries

     [IMPORTANT]
    This feature is being deprecated and replaced by statement journal entries.
    To list statement journal entries, see <</core-api/credit-account-journal-
    entries#listStatementJournalEntries, List account statement journal entries>>.

    Retrieve an array of ledger entries on a credit account's statement summary.

    This endpoint supports <</core-api/sorting-and-pagination, sorting>>.

    Args:
        account_token (str):
        statement_summary_token (str):
        expand (list[ListStatementLedgerEntriesExpandItem] | Unset):
        sort_by (ListStatementLedgerEntriesSortBy | Unset):  Default:
            ListStatementLedgerEntriesSortBy.LASTMODIFIEDTIME.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[LedgerEntry]
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            statement_summary_token=statement_summary_token,
            client=client,
            expand=expand,
            sort_by=sort_by,
        )
    ).parsed
