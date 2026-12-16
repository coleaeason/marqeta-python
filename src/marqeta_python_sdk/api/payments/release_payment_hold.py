from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_detail_response import PaymentDetailResponse
from ...types import Response


def _get_kwargs(
    account_token: str,
    payment_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/payments/{payment_token}/releasehold".format(
            account_token=quote(str(account_token), safe=""),
            payment_token=quote(str(payment_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaymentDetailResponse:
    if response.status_code == 200:
        response_200 = PaymentDetailResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentDetailResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    payment_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | PaymentDetailResponse]:
    """Release payment hold

     Manually release a payment hold on a credit account.

    Args:
        account_token (str):
        payment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentDetailResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_token=payment_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    payment_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | PaymentDetailResponse | None:
    """Release payment hold

     Manually release a payment hold on a credit account.

    Args:
        account_token (str):
        payment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentDetailResponse
    """

    return sync_detailed(
        account_token=account_token,
        payment_token=payment_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    payment_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | PaymentDetailResponse]:
    """Release payment hold

     Manually release a payment hold on a credit account.

    Args:
        account_token (str):
        payment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentDetailResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_token=payment_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    payment_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | PaymentDetailResponse | None:
    """Release payment hold

     Manually release a payment hold on a credit account.

    Args:
        account_token (str):
        payment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentDetailResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            payment_token=payment_token,
            client=client,
        )
    ).parsed
