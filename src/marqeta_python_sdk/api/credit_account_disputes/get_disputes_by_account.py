from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.dispute_response_page import DisputeResponsePage
from ...models.dispute_status import DisputeStatus
from ...models.error import Error
from ...models.get_disputes_by_account_sort_by import GetDisputesByAccountSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: GetDisputesByAccountSortBy | Unset = GetDisputesByAccountSortBy.VALUE_1,
    ledger_entry_tokens: list[str] | Unset = UNSET,
    statuses: list[DisputeStatus] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_ledger_entry_tokens: list[str] | Unset = UNSET
    if not isinstance(ledger_entry_tokens, Unset):
        json_ledger_entry_tokens = ledger_entry_tokens

    params["ledger_entry_tokens"] = json_ledger_entry_tokens

    json_statuses: list[str] | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = []
        for statuses_item_data in statuses:
            statuses_item = statuses_item_data.value
            json_statuses.append(statuses_item)

    params["statuses"] = json_statuses

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/disputes".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DisputeResponsePage | Error:
    if response.status_code == 200:
        response_200 = DisputeResponsePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DisputeResponsePage | Error]:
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
    sort_by: GetDisputesByAccountSortBy | Unset = GetDisputesByAccountSortBy.VALUE_1,
    ledger_entry_tokens: list[str] | Unset = UNSET,
    statuses: list[DisputeStatus] | Unset = UNSET,
) -> Response[DisputeResponsePage | Error]:
    """List account disputes

     Retrieve an array of disputes on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetDisputesByAccountSortBy | Unset):  Default:
            GetDisputesByAccountSortBy.VALUE_1.
        ledger_entry_tokens (list[str] | Unset):
        statuses (list[DisputeStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeResponsePage | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        ledger_entry_tokens=ledger_entry_tokens,
        statuses=statuses,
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
    sort_by: GetDisputesByAccountSortBy | Unset = GetDisputesByAccountSortBy.VALUE_1,
    ledger_entry_tokens: list[str] | Unset = UNSET,
    statuses: list[DisputeStatus] | Unset = UNSET,
) -> DisputeResponsePage | Error | None:
    """List account disputes

     Retrieve an array of disputes on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetDisputesByAccountSortBy | Unset):  Default:
            GetDisputesByAccountSortBy.VALUE_1.
        ledger_entry_tokens (list[str] | Unset):
        statuses (list[DisputeStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeResponsePage | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        ledger_entry_tokens=ledger_entry_tokens,
        statuses=statuses,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: GetDisputesByAccountSortBy | Unset = GetDisputesByAccountSortBy.VALUE_1,
    ledger_entry_tokens: list[str] | Unset = UNSET,
    statuses: list[DisputeStatus] | Unset = UNSET,
) -> Response[DisputeResponsePage | Error]:
    """List account disputes

     Retrieve an array of disputes on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetDisputesByAccountSortBy | Unset):  Default:
            GetDisputesByAccountSortBy.VALUE_1.
        ledger_entry_tokens (list[str] | Unset):
        statuses (list[DisputeStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeResponsePage | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        ledger_entry_tokens=ledger_entry_tokens,
        statuses=statuses,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: GetDisputesByAccountSortBy | Unset = GetDisputesByAccountSortBy.VALUE_1,
    ledger_entry_tokens: list[str] | Unset = UNSET,
    statuses: list[DisputeStatus] | Unset = UNSET,
) -> DisputeResponsePage | Error | None:
    """List account disputes

     Retrieve an array of disputes on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetDisputesByAccountSortBy | Unset):  Default:
            GetDisputesByAccountSortBy.VALUE_1.
        ledger_entry_tokens (list[str] | Unset):
        statuses (list[DisputeStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeResponsePage | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
            ledger_entry_tokens=ledger_entry_tokens,
            statuses=statuses,
        )
    ).parsed
