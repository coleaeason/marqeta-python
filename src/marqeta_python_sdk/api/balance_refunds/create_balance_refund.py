from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_credit_balance_refund_req import AccountCreditBalanceRefundReq
from ...models.account_credit_balance_refund_response import AccountCreditBalanceRefundResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    *,
    body: AccountCreditBalanceRefundReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/creditbalancerefunds".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountCreditBalanceRefundResponse | Error:
    if response.status_code == 201:
        response_201 = AccountCreditBalanceRefundResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountCreditBalanceRefundResponse | Error]:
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
    body: AccountCreditBalanceRefundReq,
) -> Response[AccountCreditBalanceRefundResponse | Error]:
    """Create balance refund

     Create a new balance refund, which can be issued to the account holder if their credit account
    balance is negative.

    Args:
        account_token (str):
        body (AccountCreditBalanceRefundReq): Contains details on a credit balance refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountCreditBalanceRefundResponse | Error]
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
    body: AccountCreditBalanceRefundReq,
) -> AccountCreditBalanceRefundResponse | Error | None:
    """Create balance refund

     Create a new balance refund, which can be issued to the account holder if their credit account
    balance is negative.

    Args:
        account_token (str):
        body (AccountCreditBalanceRefundReq): Contains details on a credit balance refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountCreditBalanceRefundResponse | Error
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
    body: AccountCreditBalanceRefundReq,
) -> Response[AccountCreditBalanceRefundResponse | Error]:
    """Create balance refund

     Create a new balance refund, which can be issued to the account holder if their credit account
    balance is negative.

    Args:
        account_token (str):
        body (AccountCreditBalanceRefundReq): Contains details on a credit balance refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountCreditBalanceRefundResponse | Error]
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
    body: AccountCreditBalanceRefundReq,
) -> AccountCreditBalanceRefundResponse | Error | None:
    """Create balance refund

     Create a new balance refund, which can be issued to the account holder if their credit account
    balance is negative.

    Args:
        account_token (str):
        body (AccountCreditBalanceRefundReq): Contains details on a credit balance refund.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountCreditBalanceRefundResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            body=body,
        )
    ).parsed
