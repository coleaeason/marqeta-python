from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.control_token_request import ControlTokenRequest
from ...models.control_token_response import ControlTokenResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ControlTokenRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/pins/controltoken",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ControlTokenResponse | None:
    if response.status_code == 201:
        response_201 = ControlTokenResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ControlTokenResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ControlTokenRequest | Unset = UNSET,
) -> Response[Any | ControlTokenResponse]:
    """Create PIN control token

     Creates a control token necessary when creating or updating a card's personal identification number
    (PIN).

    Creating, updating, or revealing a card's PIN is a two-step process.
    You must first create the control token that is required to create the PIN, and then you create,
    update, or reveal the PIN itself.

    The lifespan of the control token in a production environment is either five minutes or one hour
    from creation, depending on the token type.
    If multiple tokens are requested for a single card, only the most recent one is valid.
    Once redeemed, a token cannot be reused.

    Args:
        body (ControlTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ControlTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ControlTokenRequest | Unset = UNSET,
) -> Any | ControlTokenResponse | None:
    """Create PIN control token

     Creates a control token necessary when creating or updating a card's personal identification number
    (PIN).

    Creating, updating, or revealing a card's PIN is a two-step process.
    You must first create the control token that is required to create the PIN, and then you create,
    update, or reveal the PIN itself.

    The lifespan of the control token in a production environment is either five minutes or one hour
    from creation, depending on the token type.
    If multiple tokens are requested for a single card, only the most recent one is valid.
    Once redeemed, a token cannot be reused.

    Args:
        body (ControlTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ControlTokenResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ControlTokenRequest | Unset = UNSET,
) -> Response[Any | ControlTokenResponse]:
    """Create PIN control token

     Creates a control token necessary when creating or updating a card's personal identification number
    (PIN).

    Creating, updating, or revealing a card's PIN is a two-step process.
    You must first create the control token that is required to create the PIN, and then you create,
    update, or reveal the PIN itself.

    The lifespan of the control token in a production environment is either five minutes or one hour
    from creation, depending on the token type.
    If multiple tokens are requested for a single card, only the most recent one is valid.
    Once redeemed, a token cannot be reused.

    Args:
        body (ControlTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ControlTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ControlTokenRequest | Unset = UNSET,
) -> Any | ControlTokenResponse | None:
    """Create PIN control token

     Creates a control token necessary when creating or updating a card's personal identification number
    (PIN).

    Creating, updating, or revealing a card's PIN is a two-step process.
    You must first create the control token that is required to create the PIN, and then you create,
    update, or reveal the PIN itself.

    The lifespan of the control token in a production environment is either five minutes or one hour
    from creation, depending on the token type.
    If multiple tokens are requested for a single card, only the most recent one is valid.
    Once redeemed, a token cannot be reused.

    Args:
        body (ControlTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ControlTokenResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
