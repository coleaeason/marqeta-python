from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_reminder_response import PaymentReminderResponse
from ...types import Response


def _get_kwargs(
    account_token: str,
    statement_summary_token: str,
    token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/statements/{statement_summary_token}/paymentreminders/{token}".format(
            account_token=quote(str(account_token), safe=""),
            statement_summary_token=quote(str(statement_summary_token), safe=""),
            token=quote(str(token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaymentReminderResponse:
    if response.status_code == 200:
        response_200 = PaymentReminderResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentReminderResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    statement_summary_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | PaymentReminderResponse]:
    """Get payment reminder

     Retrieve a single payment reminder on a specific statement summary

    Args:
        account_token (str):
        statement_summary_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentReminderResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    statement_summary_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> Error | PaymentReminderResponse | None:
    """Get payment reminder

     Retrieve a single payment reminder on a specific statement summary

    Args:
        account_token (str):
        statement_summary_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentReminderResponse
    """

    return sync_detailed(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        token=token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    statement_summary_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | PaymentReminderResponse]:
    """Get payment reminder

     Retrieve a single payment reminder on a specific statement summary

    Args:
        account_token (str):
        statement_summary_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentReminderResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    statement_summary_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> Error | PaymentReminderResponse | None:
    """Get payment reminder

     Retrieve a single payment reminder on a specific statement summary

    Args:
        account_token (str):
        statement_summary_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentReminderResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            statement_summary_token=statement_summary_token,
            token=token,
            client=client,
        )
    ).parsed
