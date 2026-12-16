from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.digital_wallet_samsung_pay_provision_request import DigitalWalletSamsungPayProvisionRequest
from ...models.digital_wallet_samsung_pay_provision_response import DigitalWalletSamsungPayProvisionResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DigitalWalletSamsungPayProvisionRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwalletprovisionrequests/samsungpay",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DigitalWalletSamsungPayProvisionResponse | None:
    if response.status_code == 201:
        response_201 = DigitalWalletSamsungPayProvisionResponse.from_dict(response.json())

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
) -> Response[Any | DigitalWalletSamsungPayProvisionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DigitalWalletSamsungPayProvisionRequest | Unset = UNSET,
) -> Response[Any | DigitalWalletSamsungPayProvisionResponse]:
    """Create digital wallet token provisioning request for Samsung Wallet

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into Samsung
    Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletSamsungPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletSamsungPayProvisionResponse]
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
    body: DigitalWalletSamsungPayProvisionRequest | Unset = UNSET,
) -> Any | DigitalWalletSamsungPayProvisionResponse | None:
    """Create digital wallet token provisioning request for Samsung Wallet

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into Samsung
    Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletSamsungPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletSamsungPayProvisionResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DigitalWalletSamsungPayProvisionRequest | Unset = UNSET,
) -> Response[Any | DigitalWalletSamsungPayProvisionResponse]:
    """Create digital wallet token provisioning request for Samsung Wallet

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into Samsung
    Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletSamsungPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletSamsungPayProvisionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DigitalWalletSamsungPayProvisionRequest | Unset = UNSET,
) -> Any | DigitalWalletSamsungPayProvisionResponse | None:
    """Create digital wallet token provisioning request for Samsung Wallet

     [NOTE]
    This endpoint is limited in availability.
    For more information, contact your Marqeta representative.

    Use this endpoint to return card data for use in provisioning a digital wallet token into Samsung
    Wallet.

    The returned card data is encrypted using the digital wallet provider's encryption key, thereby
    reducing your PCI compliance overhead.

    Args:
        body (DigitalWalletSamsungPayProvisionRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletSamsungPayProvisionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
