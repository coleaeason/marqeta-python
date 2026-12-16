from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.refund_response import RefundResponse
from ...models.refund_transition_request import RefundTransitionRequest
from ...types import Response


def _get_kwargs(
    account_token: str,
    refund_token: str,
    *,
    body: RefundTransitionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/refunds/{refund_token}/transitions".format(
            account_token=quote(str(account_token), safe=""),
            refund_token=quote(str(refund_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RefundResponse:
    if response.status_code == 201:
        response_201 = RefundResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | RefundResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    body: RefundTransitionRequest,
) -> Response[Error | RefundResponse]:
    """Transition account refund status

     Use the `/accounts/{account_token}/refunds/{refund_token}/transitions` endpoint to transition a
    credit account refund's status to a new status.

    Args:
        account_token (str):
        refund_token (str):
        body (RefundTransitionRequest): Request used to transition the status of a refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefundResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        refund_token=refund_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    body: RefundTransitionRequest,
) -> Error | RefundResponse | None:
    """Transition account refund status

     Use the `/accounts/{account_token}/refunds/{refund_token}/transitions` endpoint to transition a
    credit account refund's status to a new status.

    Args:
        account_token (str):
        refund_token (str):
        body (RefundTransitionRequest): Request used to transition the status of a refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefundResponse
    """

    return sync_detailed(
        account_token=account_token,
        refund_token=refund_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    body: RefundTransitionRequest,
) -> Response[Error | RefundResponse]:
    """Transition account refund status

     Use the `/accounts/{account_token}/refunds/{refund_token}/transitions` endpoint to transition a
    credit account refund's status to a new status.

    Args:
        account_token (str):
        refund_token (str):
        body (RefundTransitionRequest): Request used to transition the status of a refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefundResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        refund_token=refund_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    body: RefundTransitionRequest,
) -> Error | RefundResponse | None:
    """Transition account refund status

     Use the `/accounts/{account_token}/refunds/{refund_token}/transitions` endpoint to transition a
    credit account refund's status to a new status.

    Args:
        account_token (str):
        refund_token (str):
        body (RefundTransitionRequest): Request used to transition the status of a refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefundResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            refund_token=refund_token,
            client=client,
            body=body,
        )
    ).parsed
