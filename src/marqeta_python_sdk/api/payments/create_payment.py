from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_create_req import PaymentCreateReq
from ...models.payment_detail_response import PaymentDetailResponse
from ...types import Response


def _get_kwargs(
    account_token: str,
    *,
    body: PaymentCreateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/payments".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaymentDetailResponse:
    if response.status_code == 201:
        response_201 = PaymentDetailResponse.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: PaymentCreateReq,
) -> Response[Error | PaymentDetailResponse]:
    """Create account payment

     Create a new payment to apply toward a credit account's balance.

    Args:
        account_token (str):
        body (PaymentCreateReq): Object that is created when a user pays a portion or all of their
            statement balance.

            Applies to immediate payments only.
            Once the value is set to `ACTIVE`, it cannot be edited or deleted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentDetailResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentCreateReq,
) -> Error | PaymentDetailResponse | None:
    """Create account payment

     Create a new payment to apply toward a credit account's balance.

    Args:
        account_token (str):
        body (PaymentCreateReq): Object that is created when a user pays a portion or all of their
            statement balance.

            Applies to immediate payments only.
            Once the value is set to `ACTIVE`, it cannot be edited or deleted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentDetailResponse
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentCreateReq,
) -> Response[Error | PaymentDetailResponse]:
    """Create account payment

     Create a new payment to apply toward a credit account's balance.

    Args:
        account_token (str):
        body (PaymentCreateReq): Object that is created when a user pays a portion or all of their
            statement balance.

            Applies to immediate payments only.
            Once the value is set to `ACTIVE`, it cannot be edited or deleted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentDetailResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentCreateReq,
) -> Error | PaymentDetailResponse | None:
    """Create account payment

     Create a new payment to apply toward a credit account's balance.

    Args:
        account_token (str):
        body (PaymentCreateReq): Object that is created when a user pays a portion or all of their
            statement balance.

            Applies to immediate payments only.
            Once the value is set to `ACTIVE`, it cannot be edited or deleted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentDetailResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            body=body,
        )
    ).parsed
