from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bank_transfer_transition_list_response import BankTransferTransitionListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    token: str | Unset = UNSET,
    bank_transfer_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    statuses: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["token"] = token

    params["bank_transfer_token"] = bank_transfer_token

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params["statuses"] = statuses

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/banktransfers/ach/transitions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | BankTransferTransitionListResponse | None:
    if response.status_code == 200:
        response_200 = BankTransferTransitionListResponse.from_dict(response.json())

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
) -> Response[Any | BankTransferTransitionListResponse]:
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
    token: str | Unset = UNSET,
    bank_transfer_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    statuses: str | Unset = UNSET,
) -> Response[Any | BankTransferTransitionListResponse]:
    """Lists all bank transfer transitions

    Args:
        count (int | Unset):  Default: 5.
        token (str | Unset):
        bank_transfer_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        statuses (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BankTransferTransitionListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        token=token,
        bank_transfer_token=bank_transfer_token,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    token: str | Unset = UNSET,
    bank_transfer_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    statuses: str | Unset = UNSET,
) -> Any | BankTransferTransitionListResponse | None:
    """Lists all bank transfer transitions

    Args:
        count (int | Unset):  Default: 5.
        token (str | Unset):
        bank_transfer_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        statuses (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BankTransferTransitionListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        token=token,
        bank_transfer_token=bank_transfer_token,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    token: str | Unset = UNSET,
    bank_transfer_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    statuses: str | Unset = UNSET,
) -> Response[Any | BankTransferTransitionListResponse]:
    """Lists all bank transfer transitions

    Args:
        count (int | Unset):  Default: 5.
        token (str | Unset):
        bank_transfer_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        statuses (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BankTransferTransitionListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        token=token,
        bank_transfer_token=bank_transfer_token,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    token: str | Unset = UNSET,
    bank_transfer_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    statuses: str | Unset = UNSET,
) -> Any | BankTransferTransitionListResponse | None:
    """Lists all bank transfer transitions

    Args:
        count (int | Unset):  Default: 5.
        token (str | Unset):
        bank_transfer_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        statuses (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BankTransferTransitionListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            token=token,
            bank_transfer_token=bank_transfer_token,
            start_index=start_index,
            sort_by=sort_by,
            statuses=statuses,
        )
    ).parsed
