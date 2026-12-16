from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pin_reveal_request import PinRevealRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PinRevealRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/pins/reveal",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 500:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PinRevealRequest | Unset = UNSET,
) -> Response[Any]:
    """Reveal PIN

     Reveals the personal identification number (PIN) of an existing, active card.
    Be aware that while a cardholder can only set a four-digit PIN using the Marqeta Set PIN widget or
    `PUT /pins` API, you may see a four-, five-, or six-digit PIN in cases where your cardholders have
    set a new PIN at an automated teller machine.

    [WARNING]
    Only use this endpoint to access a PIN in order to reveal it to its cardholder.
    Do not use this endpoint for the purpose of storing a PIN at any location.

    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process
    sensitive card data such as the cardholder's primary account number (PAN), personal identification
    number (PIN), and card expiration date.

    If you want to update a card's PIN instead, send a `PUT` request to the `/pins` endpoint.
    See <</core-api/pins#putPins, Create or Update PIN>> on this page for details.

    Revealing a card's PIN is a two-step process.
    You must first create a new control token for the card by sending a `POST` request to
    `/pins/controltoken`, and then use that token to reveal the PIN.

    Args:
        body (PinRevealRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PinRevealRequest | Unset = UNSET,
) -> Response[Any]:
    """Reveal PIN

     Reveals the personal identification number (PIN) of an existing, active card.
    Be aware that while a cardholder can only set a four-digit PIN using the Marqeta Set PIN widget or
    `PUT /pins` API, you may see a four-, five-, or six-digit PIN in cases where your cardholders have
    set a new PIN at an automated teller machine.

    [WARNING]
    Only use this endpoint to access a PIN in order to reveal it to its cardholder.
    Do not use this endpoint for the purpose of storing a PIN at any location.

    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process
    sensitive card data such as the cardholder's primary account number (PAN), personal identification
    number (PIN), and card expiration date.

    If you want to update a card's PIN instead, send a `PUT` request to the `/pins` endpoint.
    See <</core-api/pins#putPins, Create or Update PIN>> on this page for details.

    Revealing a card's PIN is a two-step process.
    You must first create a new control token for the card by sending a `POST` request to
    `/pins/controltoken`, and then use that token to reveal the PIN.

    Args:
        body (PinRevealRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
