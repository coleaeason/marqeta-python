from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_holder_group_list_response import AccountHolderGroupListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accountholdergroups",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountHolderGroupListResponse | Any | None:
    if response.status_code == 200:
        response_200 = AccountHolderGroupListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountHolderGroupListResponse | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[AccountHolderGroupListResponse | Any]:
    """Lists account holder groups

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountHolderGroupListResponse | Any]
    """

    kwargs = _get_kwargs(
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
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> AccountHolderGroupListResponse | Any | None:
    """Lists account holder groups

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountHolderGroupListResponse | Any
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[AccountHolderGroupListResponse | Any]:
    """Lists account holder groups

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountHolderGroupListResponse | Any]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> AccountHolderGroupListResponse | Any | None:
    """Lists account holder groups

    Args:
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountHolderGroupListResponse | Any
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
