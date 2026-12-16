from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_schedule_transition_create_req import PaymentScheduleTransitionCreateReq
from ...models.payment_schedule_transition_response import PaymentScheduleTransitionResponse
from ...types import Response


def _get_kwargs(
    account_token: str,
    payment_schedule_token: str,
    *,
    body: PaymentScheduleTransitionCreateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/paymentschedules/{payment_schedule_token}/transitions".format(
            account_token=quote(str(account_token), safe=""),
            payment_schedule_token=quote(str(payment_schedule_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaymentScheduleTransitionResponse:
    if response.status_code == 201:
        response_201 = PaymentScheduleTransitionResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentScheduleTransitionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentScheduleTransitionCreateReq,
) -> Response[Error | PaymentScheduleTransitionResponse]:
    """Create payment schedule transition

     Transition a payment schedule to a new status.

    Args:
        account_token (str):
        payment_schedule_token (str):
        body (PaymentScheduleTransitionCreateReq): Details to create a payment schedule transition

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentScheduleTransitionResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_schedule_token=payment_schedule_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentScheduleTransitionCreateReq,
) -> Error | PaymentScheduleTransitionResponse | None:
    """Create payment schedule transition

     Transition a payment schedule to a new status.

    Args:
        account_token (str):
        payment_schedule_token (str):
        body (PaymentScheduleTransitionCreateReq): Details to create a payment schedule transition

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentScheduleTransitionResponse
    """

    return sync_detailed(
        account_token=account_token,
        payment_schedule_token=payment_schedule_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentScheduleTransitionCreateReq,
) -> Response[Error | PaymentScheduleTransitionResponse]:
    """Create payment schedule transition

     Transition a payment schedule to a new status.

    Args:
        account_token (str):
        payment_schedule_token (str):
        body (PaymentScheduleTransitionCreateReq): Details to create a payment schedule transition

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentScheduleTransitionResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_schedule_token=payment_schedule_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    body: PaymentScheduleTransitionCreateReq,
) -> Error | PaymentScheduleTransitionResponse | None:
    """Create payment schedule transition

     Transition a payment schedule to a new status.

    Args:
        account_token (str):
        payment_schedule_token (str):
        body (PaymentScheduleTransitionCreateReq): Details to create a payment schedule transition

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentScheduleTransitionResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            payment_schedule_token=payment_schedule_token,
            client=client,
            body=body,
        )
    ).parsed
