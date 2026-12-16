from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.program_reserve_transaction_list_response import ProgramReserveTransactionListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/programreserve/transactions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ProgramReserveTransactionListResponse | None:
    if response.status_code == 200:
        response_200 = ProgramReserveTransactionListResponse.from_dict(response.json())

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
) -> Response[Any | ProgramReserveTransactionListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Response[Any | ProgramReserveTransactionListResponse]:
    """List program reserve transactions

     Use this endpoint to return a list of credits and debits made to your program reserve account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProgramReserveTransactionListResponse]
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
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Any | ProgramReserveTransactionListResponse | None:
    """List program reserve transactions

     Use this endpoint to return a list of credits and debits made to your program reserve account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProgramReserveTransactionListResponse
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
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Response[Any | ProgramReserveTransactionListResponse]:
    """List program reserve transactions

     Use this endpoint to return a list of credits and debits made to your program reserve account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProgramReserveTransactionListResponse]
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
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Any | ProgramReserveTransactionListResponse | None:
    """List program reserve transactions

     Use this endpoint to return a list of credits and debits made to your program reserve account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProgramReserveTransactionListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
