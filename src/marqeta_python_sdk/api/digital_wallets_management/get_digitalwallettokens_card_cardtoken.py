from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.digital_wallet_token_list_response import DigitalWalletTokenListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    card_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-id",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallettokens/card/{card_token}".format(
            card_token=quote(str(card_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DigitalWalletTokenListResponse | None:
    if response.status_code == 200:
        response_200 = DigitalWalletTokenListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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
) -> Response[Any | DigitalWalletTokenListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-id",
) -> Response[Any | DigitalWalletTokenListResponse]:
    """List digital wallet tokens for card

     Use this endpoint to return an array of all digital wallet tokens for a particular card.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        card_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenListResponse]
    """

    kwargs = _get_kwargs(
        card_token=card_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-id",
) -> Any | DigitalWalletTokenListResponse | None:
    """List digital wallet tokens for card

     Use this endpoint to return an array of all digital wallet tokens for a particular card.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        card_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenListResponse
    """

    return sync_detailed(
        card_token=card_token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-id",
) -> Response[Any | DigitalWalletTokenListResponse]:
    """List digital wallet tokens for card

     Use this endpoint to return an array of all digital wallet tokens for a particular card.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        card_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenListResponse]
    """

    kwargs = _get_kwargs(
        card_token=card_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-id",
) -> Any | DigitalWalletTokenListResponse | None:
    """List digital wallet tokens for card

     Use this endpoint to return an array of all digital wallet tokens for a particular card.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        card_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-id'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenListResponse
    """

    return (
        await asyncio_detailed(
            card_token=card_token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
