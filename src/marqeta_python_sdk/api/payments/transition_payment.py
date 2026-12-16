from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_transition_req import PaymentTransitionReq
from ...models.payment_transition_response import PaymentTransitionResponse
from ...types import Response


def _get_kwargs(
    account_token: str,
    payment_token: str,
    *,
    body: PaymentTransitionReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/payments/{payment_token}/transitions".format(
            account_token=quote(str(account_token), safe=""),
            payment_token=quote(str(payment_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaymentTransitionResponse:
    if response.status_code == 201:
        response_201 = PaymentTransitionResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentTransitionResponse]:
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
    body: PaymentTransitionReq,
) -> Response[Error | PaymentTransitionResponse]:
    """Transition account payment status

     Transition a credit account payment's status to a new status.

    Args:
        account_token (str):
        payment_token (str):
        body (PaymentTransitionReq): Request used to transition the status of a payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentTransitionResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_token=payment_token,
        body=body,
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
    body: PaymentTransitionReq,
) -> Error | PaymentTransitionResponse | None:
    """Transition account payment status

     Transition a credit account payment's status to a new status.

    Args:
        account_token (str):
        payment_token (str):
        body (PaymentTransitionReq): Request used to transition the status of a payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentTransitionResponse
    """

    return sync_detailed(
        account_token=account_token,
        payment_token=payment_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    payment_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentTransitionReq,
) -> Response[Error | PaymentTransitionResponse]:
    """Transition account payment status

     Transition a credit account payment's status to a new status.

    Args:
        account_token (str):
        payment_token (str):
        body (PaymentTransitionReq): Request used to transition the status of a payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentTransitionResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_token=payment_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    payment_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentTransitionReq,
) -> Error | PaymentTransitionResponse | None:
    """Transition account payment status

     Transition a credit account payment's status to a new status.

    Args:
        account_token (str):
        payment_token (str):
        body (PaymentTransitionReq): Request used to transition the status of a payment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentTransitionResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            payment_token=payment_token,
            client=client,
            body=body,
        )
    ).parsed
