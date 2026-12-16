from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.mcc_group_list_response import MCCGroupListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    mcc: str | Unset = UNSET,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["mcc"] = mcc

    params["count"] = count

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/mccgroups",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | MCCGroupListResponse | None:
    if response.status_code == 200:
        response_200 = MCCGroupListResponse.from_dict(response.json())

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
) -> Response[Any | MCCGroupListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    mcc: str | Unset = UNSET,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | MCCGroupListResponse]:
    """Lists all MCC groups

    Args:
        mcc (str | Unset):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MCCGroupListResponse]
    """

    kwargs = _get_kwargs(
        mcc=mcc,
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
    mcc: str | Unset = UNSET,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | MCCGroupListResponse | None:
    """Lists all MCC groups

    Args:
        mcc (str | Unset):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MCCGroupListResponse
    """

    return sync_detailed(
        client=client,
        mcc=mcc,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    mcc: str | Unset = UNSET,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | MCCGroupListResponse]:
    """Lists all MCC groups

    Args:
        mcc (str | Unset):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MCCGroupListResponse]
    """

    kwargs = _get_kwargs(
        mcc=mcc,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    mcc: str | Unset = UNSET,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | MCCGroupListResponse | None:
    """Lists all MCC groups

    Args:
        mcc (str | Unset):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MCCGroupListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            mcc=mcc,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
