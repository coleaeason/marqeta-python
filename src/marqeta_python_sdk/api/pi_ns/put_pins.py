from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pin_request import PinRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PinRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/pins",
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

    if response.status_code == 412:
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
    body: PinRequest | Unset = UNSET,
) -> Response[Any]:
    """Create or update PIN

     Creates or updates a personal identification number (PIN) for an existing card.
    Although cardholders might choose a four-, five-, or six-digit PIN if they set their PIN at an
    automated teller machine, they can only set a four-digit PIN using Marqeta's Set PIN widget or the
    create or update PIN endpoint (`PUT /pins`).
    Cardholders can update their PIN through the API regardless of its length, but the new PIN value
    they choose must contain four digits.

    If you want to manage a card's PIN, first create a new control token for the card by sending a
    `POST` request to `/pins/controltoken`, and then use that token to update the PIN.
    You must create a card before you can manage a PIN.

    Unless PIN reveal functionality has been enabled for your program, you cannot retrieve a PIN that
    has previously been created.
    If the PIN has been forgotten, you must either update the card's PIN or create a new card and PIN.

    If you have enabled PIN reveal functionality for your program, you can send a `POST` request to the
    `/pins/reveal` endpoint to retrieve an existing PIN.
    See <</core-api/pins#revealPins, Reveal PIN>> on this page for details.

    [WARNING]
    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process
    sensitive card data such as the cardholder's primary account number (PAN), personal identification
    number (PIN), and card expiration date.

    Args:
        body (PinRequest | Unset):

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
    body: PinRequest | Unset = UNSET,
) -> Response[Any]:
    """Create or update PIN

     Creates or updates a personal identification number (PIN) for an existing card.
    Although cardholders might choose a four-, five-, or six-digit PIN if they set their PIN at an
    automated teller machine, they can only set a four-digit PIN using Marqeta's Set PIN widget or the
    create or update PIN endpoint (`PUT /pins`).
    Cardholders can update their PIN through the API regardless of its length, but the new PIN value
    they choose must contain four digits.

    If you want to manage a card's PIN, first create a new control token for the card by sending a
    `POST` request to `/pins/controltoken`, and then use that token to update the PIN.
    You must create a card before you can manage a PIN.

    Unless PIN reveal functionality has been enabled for your program, you cannot retrieve a PIN that
    has previously been created.
    If the PIN has been forgotten, you must either update the card's PIN or create a new card and PIN.

    If you have enabled PIN reveal functionality for your program, you can send a `POST` request to the
    `/pins/reveal` endpoint to retrieve an existing PIN.
    See <</core-api/pins#revealPins, Reveal PIN>> on this page for details.

    [WARNING]
    Sending a request to this endpoint requires PCI DSS compliance.
    You must comply with PCI DSS data security requirements if you want to store, transmit, or process
    sensitive card data such as the cardholder's primary account number (PAN), personal identification
    number (PIN), and card expiration date.

    Args:
        body (PinRequest | Unset):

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
