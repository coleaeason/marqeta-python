from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.card_group_page import CardGroupPage
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    card_tokens: list[str] | Unset = UNSET,
    count: int | Unset = UNSET,
    start_index: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_card_tokens: list[str] | Unset = UNSET
    if not isinstance(card_tokens, Unset):
        json_card_tokens = card_tokens

    params["card_tokens"] = json_card_tokens

    params["count"] = count

    params["start_index"] = start_index

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cardgroups",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CardGroupPage | Error:
    if response.status_code == 200:
        response_200 = CardGroupPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CardGroupPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    card_tokens: list[str] | Unset = UNSET,
    count: int | Unset = UNSET,
    start_index: int | Unset = UNSET,
) -> Response[CardGroupPage | Error]:
    """List Card Groups

     Get a list of all card groups in the program

    Args:
        card_tokens (list[str] | Unset):
        count (int | Unset):
        start_index (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CardGroupPage | Error]
    """

    kwargs = _get_kwargs(
        card_tokens=card_tokens,
        count=count,
        start_index=start_index,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    card_tokens: list[str] | Unset = UNSET,
    count: int | Unset = UNSET,
    start_index: int | Unset = UNSET,
) -> CardGroupPage | Error | None:
    """List Card Groups

     Get a list of all card groups in the program

    Args:
        card_tokens (list[str] | Unset):
        count (int | Unset):
        start_index (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CardGroupPage | Error
    """

    return sync_detailed(
        client=client,
        card_tokens=card_tokens,
        count=count,
        start_index=start_index,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    card_tokens: list[str] | Unset = UNSET,
    count: int | Unset = UNSET,
    start_index: int | Unset = UNSET,
) -> Response[CardGroupPage | Error]:
    """List Card Groups

     Get a list of all card groups in the program

    Args:
        card_tokens (list[str] | Unset):
        count (int | Unset):
        start_index (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CardGroupPage | Error]
    """

    kwargs = _get_kwargs(
        card_tokens=card_tokens,
        count=count,
        start_index=start_index,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    card_tokens: list[str] | Unset = UNSET,
    count: int | Unset = UNSET,
    start_index: int | Unset = UNSET,
) -> CardGroupPage | Error | None:
    """List Card Groups

     Get a list of all card groups in the program

    Args:
        card_tokens (list[str] | Unset):
        count (int | Unset):
        start_index (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CardGroupPage | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            card_tokens=card_tokens,
            count=count,
            start_index=start_index,
        )
    ).parsed
