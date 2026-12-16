from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.digital_wallet_x_pay_provision_request import DigitalWalletXPayProvisionRequest
from ...models.digital_wallet_x_pay_provision_response import DigitalWalletXPayProvisionResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DigitalWalletXPayProvisionRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwalletprovisionrequests/xpay",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DigitalWalletXPayProvisionResponse | None:
    if response.status_code == 201:
        response_201 = DigitalWalletXPayProvisionResponse.from_dict(response.json())

        return response_201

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
) -> Response[Any | DigitalWalletXPayProvisionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DigitalWalletXPayProvisionRequest | Unset = UNSET,
) -> Response[Any | DigitalWalletXPayProvisionResponse]:
    """Create digital wallet token provisioning request for XPay

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into an XPay
    digital wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletXPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletXPayProvisionResponse]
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
    body: DigitalWalletXPayProvisionRequest | Unset = UNSET,
) -> Any | DigitalWalletXPayProvisionResponse | None:
    """Create digital wallet token provisioning request for XPay

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into an XPay
    digital wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletXPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletXPayProvisionResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DigitalWalletXPayProvisionRequest | Unset = UNSET,
) -> Response[Any | DigitalWalletXPayProvisionResponse]:
    """Create digital wallet token provisioning request for XPay

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into an XPay
    digital wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletXPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletXPayProvisionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DigitalWalletXPayProvisionRequest | Unset = UNSET,
) -> Any | DigitalWalletXPayProvisionResponse | None:
    """Create digital wallet token provisioning request for XPay

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into an XPay
    digital wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletXPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletXPayProvisionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
