from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.retry_ach_payment_req import RetryAchPaymentReq
from ...types import Response


def _get_kwargs(
    short_code: str,
    *,
    body: RetryAchPaymentReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/{short_code}/retryachpayments".format(
            short_code=quote(str(short_code), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RetryAchPaymentReq:
    if response.status_code == 201:
        response_201 = RetryAchPaymentReq.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | RetryAchPaymentReq]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    short_code: str,
    *,
    client: AuthenticatedClient,
    body: RetryAchPaymentReq,
) -> Response[Error | RetryAchPaymentReq]:
    """Create a new ACHO ACH transfer

     Create a new ACHO ACH transfer for payment who's current transfer has failed and is in ERROR state.

    Args:
        short_code (str):
        body (RetryAchPaymentReq): Request body that can be used to create a new ACHO transfer for
            a given payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RetryAchPaymentReq]
    """

    kwargs = _get_kwargs(
        short_code=short_code,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    short_code: str,
    *,
    client: AuthenticatedClient,
    body: RetryAchPaymentReq,
) -> Error | RetryAchPaymentReq | None:
    """Create a new ACHO ACH transfer

     Create a new ACHO ACH transfer for payment who's current transfer has failed and is in ERROR state.

    Args:
        short_code (str):
        body (RetryAchPaymentReq): Request body that can be used to create a new ACHO transfer for
            a given payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RetryAchPaymentReq
    """

    return sync_detailed(
        short_code=short_code,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    short_code: str,
    *,
    client: AuthenticatedClient,
    body: RetryAchPaymentReq,
) -> Response[Error | RetryAchPaymentReq]:
    """Create a new ACHO ACH transfer

     Create a new ACHO ACH transfer for payment who's current transfer has failed and is in ERROR state.

    Args:
        short_code (str):
        body (RetryAchPaymentReq): Request body that can be used to create a new ACHO transfer for
            a given payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RetryAchPaymentReq]
    """

    kwargs = _get_kwargs(
        short_code=short_code,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    short_code: str,
    *,
    client: AuthenticatedClient,
    body: RetryAchPaymentReq,
) -> Error | RetryAchPaymentReq | None:
    """Create a new ACHO ACH transfer

     Create a new ACHO ACH transfer for payment who's current transfer has failed and is in ERROR state.

    Args:
        short_code (str):
        body (RetryAchPaymentReq): Request body that can be used to create a new ACHO transfer for
            a given payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RetryAchPaymentReq
    """

    return (
        await asyncio_detailed(
            short_code=short_code,
            client=client,
            body=body,
        )
    ).parsed
