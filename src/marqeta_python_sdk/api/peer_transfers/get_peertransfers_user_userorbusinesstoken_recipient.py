from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.peer_transfer_response import PeerTransferResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    user_or_business_token: str,
    *,
    count: int | Unset = 25,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/peertransfers/user/{user_or_business_token}/recipient".format(
            user_or_business_token=quote(str(user_or_business_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PeerTransferResponse | None:
    if response.status_code == 200:
        response_200 = PeerTransferResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PeerTransferResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 25,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
) -> Response[Any | PeerTransferResponse]:
    """Returns received peer transfers for a user

    Args:
        user_or_business_token (str):
        count (int | Unset):  Default: 25.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PeerTransferResponse]
    """

    kwargs = _get_kwargs(
        user_or_business_token=user_or_business_token,
        count=count,
        start_index=start_index,
        fields=fields,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 25,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
) -> Any | PeerTransferResponse | None:
    """Returns received peer transfers for a user

    Args:
        user_or_business_token (str):
        count (int | Unset):  Default: 25.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PeerTransferResponse
    """

    return sync_detailed(
        user_or_business_token=user_or_business_token,
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
    ).parsed


async def asyncio_detailed(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 25,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
) -> Response[Any | PeerTransferResponse]:
    """Returns received peer transfers for a user

    Args:
        user_or_business_token (str):
        count (int | Unset):  Default: 25.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PeerTransferResponse]
    """

    kwargs = _get_kwargs(
        user_or_business_token=user_or_business_token,
        count=count,
        start_index=start_index,
        fields=fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_or_business_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 25,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
) -> Any | PeerTransferResponse | None:
    """Returns received peer transfers for a user

    Args:
        user_or_business_token (str):
        count (int | Unset):  Default: 25.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PeerTransferResponse
    """

    return (
        await asyncio_detailed(
            user_or_business_token=user_or_business_token,
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
        )
    ).parsed
