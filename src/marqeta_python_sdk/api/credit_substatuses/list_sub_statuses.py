from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_sub_statuses_sort_by import ListSubStatusesSortBy
from ...models.list_sub_statuses_substatuses_item import ListSubStatusesSubstatusesItem
from ...models.substatus_page import SubstatusPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    substatuses: list[ListSubStatusesSubstatusesItem] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListSubStatusesSortBy | Unset = ListSubStatusesSortBy.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["account_token"] = account_token

    params["user_token"] = user_token

    params["is_active"] = is_active

    json_substatuses: list[str] | Unset = UNSET
    if not isinstance(substatuses, Unset):
        json_substatuses = []
        for substatuses_item_data in substatuses:
            substatuses_item = substatuses_item_data.value
            json_substatuses.append(substatuses_item)

    params["substatuses"] = json_substatuses

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/substatuses",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SubstatusPage:
    if response.status_code == 200:
        response_200 = SubstatusPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | SubstatusPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    substatuses: list[ListSubStatusesSubstatusesItem] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListSubStatusesSortBy | Unset = ListSubStatusesSortBy.VALUE_1,
) -> Response[Error | SubstatusPage]:
    """List substatuses

     Retrieve an array of substatuses.
    This endpoint supports <</core-api/sorting-and-pagination,sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        is_active (bool | Unset):
        substatuses (list[ListSubStatusesSubstatusesItem] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListSubStatusesSortBy | Unset):  Default: ListSubStatusesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubstatusPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        user_token=user_token,
        is_active=is_active,
        substatuses=substatuses,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    substatuses: list[ListSubStatusesSubstatusesItem] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListSubStatusesSortBy | Unset = ListSubStatusesSortBy.VALUE_1,
) -> Error | SubstatusPage | None:
    """List substatuses

     Retrieve an array of substatuses.
    This endpoint supports <</core-api/sorting-and-pagination,sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        is_active (bool | Unset):
        substatuses (list[ListSubStatusesSubstatusesItem] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListSubStatusesSortBy | Unset):  Default: ListSubStatusesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubstatusPage
    """

    return sync_detailed(
        client=client,
        account_token=account_token,
        user_token=user_token,
        is_active=is_active,
        substatuses=substatuses,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    substatuses: list[ListSubStatusesSubstatusesItem] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListSubStatusesSortBy | Unset = ListSubStatusesSortBy.VALUE_1,
) -> Response[Error | SubstatusPage]:
    """List substatuses

     Retrieve an array of substatuses.
    This endpoint supports <</core-api/sorting-and-pagination,sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        is_active (bool | Unset):
        substatuses (list[ListSubStatusesSubstatusesItem] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListSubStatusesSortBy | Unset):  Default: ListSubStatusesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SubstatusPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        user_token=user_token,
        is_active=is_active,
        substatuses=substatuses,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    is_active: bool | Unset = UNSET,
    substatuses: list[ListSubStatusesSubstatusesItem] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListSubStatusesSortBy | Unset = ListSubStatusesSortBy.VALUE_1,
) -> Error | SubstatusPage | None:
    """List substatuses

     Retrieve an array of substatuses.
    This endpoint supports <</core-api/sorting-and-pagination,sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        is_active (bool | Unset):
        substatuses (list[ListSubStatusesSubstatusesItem] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListSubStatusesSortBy | Unset):  Default: ListSubStatusesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SubstatusPage
    """

    return (
        await asyncio_detailed(
            client=client,
            account_token=account_token,
            user_token=user_token,
            is_active=is_active,
            substatuses=substatuses,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
