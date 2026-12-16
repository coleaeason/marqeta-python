from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.card_request import CardRequest
from ...models.card_response import CardResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CardRequest | Unset = UNSET,
    show_cvv_number: bool | Unset = False,
    show_pan: bool | Unset = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["show_cvv_number"] = show_cvv_number

    params["show_pan"] = show_pan

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/cards",
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | CardResponse | None:
    if response.status_code == 201:
        response_201 = CardResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | CardResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CardRequest | Unset = UNSET,
    show_cvv_number: bool | Unset = False,
    show_pan: bool | Unset = False,
) -> Response[Any | CardResponse]:
    """Creates a card

    Args:
        show_cvv_number (bool | Unset):  Default: False.
        show_pan (bool | Unset):  Default: False.
        body (CardRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        show_cvv_number=show_cvv_number,
        show_pan=show_pan,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CardRequest | Unset = UNSET,
    show_cvv_number: bool | Unset = False,
    show_pan: bool | Unset = False,
) -> Any | CardResponse | None:
    """Creates a card

    Args:
        show_cvv_number (bool | Unset):  Default: False.
        show_pan (bool | Unset):  Default: False.
        body (CardRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        show_cvv_number=show_cvv_number,
        show_pan=show_pan,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CardRequest | Unset = UNSET,
    show_cvv_number: bool | Unset = False,
    show_pan: bool | Unset = False,
) -> Response[Any | CardResponse]:
    """Creates a card

    Args:
        show_cvv_number (bool | Unset):  Default: False.
        show_pan (bool | Unset):  Default: False.
        body (CardRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        show_cvv_number=show_cvv_number,
        show_pan=show_pan,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CardRequest | Unset = UNSET,
    show_cvv_number: bool | Unset = False,
    show_pan: bool | Unset = False,
) -> Any | CardResponse | None:
    """Creates a card

    Args:
        show_cvv_number (bool | Unset):  Default: False.
        show_pan (bool | Unset):  Default: False.
        body (CardRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            show_cvv_number=show_cvv_number,
            show_pan=show_pan,
        )
    ).parsed
