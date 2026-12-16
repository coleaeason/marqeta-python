from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ledger_entries_page import LedgerEntriesPage
from ...models.list_account_ledger_entries_expand_item import ListAccountLedgerEntriesExpandItem
from ...models.list_account_ledger_entries_sort_by import ListAccountLedgerEntriesSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    statuses: list[str] | Unset = UNSET,
    description: str | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[str] | Unset = UNSET,
    amount: float | Unset = UNSET,
    expand: list[ListAccountLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountLedgerEntriesSortBy | Unset = ListAccountLedgerEntriesSortBy.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["start_date"] = start_date

    params["end_date"] = end_date

    json_statuses: list[str] | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = statuses

    params["statuses"] = json_statuses

    params["description"] = description

    params["detail_token"] = detail_token

    json_groups: list[str] | Unset = UNSET
    if not isinstance(groups, Unset):
        json_groups = groups

    params["groups"] = json_groups

    params["amount"] = amount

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
        "url": "/accounts/{account_token}/ledgerentries".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | LedgerEntriesPage:
    if response.status_code == 200:
        response_200 = LedgerEntriesPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | LedgerEntriesPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    statuses: list[str] | Unset = UNSET,
    description: str | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[str] | Unset = UNSET,
    amount: float | Unset = UNSET,
    expand: list[ListAccountLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountLedgerEntriesSortBy | Unset = ListAccountLedgerEntriesSortBy.VALUE_1,
) -> Response[Error | LedgerEntriesPage]:
    """List account ledger entries

     Retrieve an array of ledger entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2024-01-01.
        end_date (str | Unset):  Example: 2024-01-01.
        statuses (list[str] | Unset):
        description (str | Unset):
        detail_token (str | Unset):
        groups (list[str] | Unset):
        amount (float | Unset):
        expand (list[ListAccountLedgerEntriesExpandItem] | Unset):
        sort_by (ListAccountLedgerEntriesSortBy | Unset):  Default:
            ListAccountLedgerEntriesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LedgerEntriesPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        statuses=statuses,
        description=description,
        detail_token=detail_token,
        groups=groups,
        amount=amount,
        expand=expand,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    statuses: list[str] | Unset = UNSET,
    description: str | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[str] | Unset = UNSET,
    amount: float | Unset = UNSET,
    expand: list[ListAccountLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountLedgerEntriesSortBy | Unset = ListAccountLedgerEntriesSortBy.VALUE_1,
) -> Error | LedgerEntriesPage | None:
    """List account ledger entries

     Retrieve an array of ledger entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2024-01-01.
        end_date (str | Unset):  Example: 2024-01-01.
        statuses (list[str] | Unset):
        description (str | Unset):
        detail_token (str | Unset):
        groups (list[str] | Unset):
        amount (float | Unset):
        expand (list[ListAccountLedgerEntriesExpandItem] | Unset):
        sort_by (ListAccountLedgerEntriesSortBy | Unset):  Default:
            ListAccountLedgerEntriesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LedgerEntriesPage
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        statuses=statuses,
        description=description,
        detail_token=detail_token,
        groups=groups,
        amount=amount,
        expand=expand,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    statuses: list[str] | Unset = UNSET,
    description: str | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[str] | Unset = UNSET,
    amount: float | Unset = UNSET,
    expand: list[ListAccountLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountLedgerEntriesSortBy | Unset = ListAccountLedgerEntriesSortBy.VALUE_1,
) -> Response[Error | LedgerEntriesPage]:
    """List account ledger entries

     Retrieve an array of ledger entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2024-01-01.
        end_date (str | Unset):  Example: 2024-01-01.
        statuses (list[str] | Unset):
        description (str | Unset):
        detail_token (str | Unset):
        groups (list[str] | Unset):
        amount (float | Unset):
        expand (list[ListAccountLedgerEntriesExpandItem] | Unset):
        sort_by (ListAccountLedgerEntriesSortBy | Unset):  Default:
            ListAccountLedgerEntriesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LedgerEntriesPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        statuses=statuses,
        description=description,
        detail_token=detail_token,
        groups=groups,
        amount=amount,
        expand=expand,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    statuses: list[str] | Unset = UNSET,
    description: str | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[str] | Unset = UNSET,
    amount: float | Unset = UNSET,
    expand: list[ListAccountLedgerEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountLedgerEntriesSortBy | Unset = ListAccountLedgerEntriesSortBy.VALUE_1,
) -> Error | LedgerEntriesPage | None:
    """List account ledger entries

     Retrieve an array of ledger entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):  Example: 2024-01-01.
        end_date (str | Unset):  Example: 2024-01-01.
        statuses (list[str] | Unset):
        description (str | Unset):
        detail_token (str | Unset):
        groups (list[str] | Unset):
        amount (float | Unset):
        expand (list[ListAccountLedgerEntriesExpandItem] | Unset):
        sort_by (ListAccountLedgerEntriesSortBy | Unset):  Default:
            ListAccountLedgerEntriesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LedgerEntriesPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            count=count,
            start_index=start_index,
            start_date=start_date,
            end_date=end_date,
            statuses=statuses,
            description=description,
            detail_token=detail_token,
            groups=groups,
            amount=amount,
            expand=expand,
            sort_by=sort_by,
        )
    ).parsed
