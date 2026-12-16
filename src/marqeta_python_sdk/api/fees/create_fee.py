from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_fee_req import AccountFeeReq
from ...models.account_fee_response import AccountFeeResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    *,
    body: AccountFeeReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/fees".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountFeeResponse | Error:
    if response.status_code == 201:
        response_201 = AccountFeeResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountFeeResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: AccountFeeReq,
) -> Response[AccountFeeResponse | Error]:
    """Create fee for an account

     Create a fee for an existing credit account.

    Args:
        account_token (str):
        body (AccountFeeReq): Contains information relevant to creating an account fee.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountFeeResponse | Error]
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
    client: AuthenticatedClient | Client,
    body: AccountFeeReq,
) -> AccountFeeResponse | Error | None:
    """Create fee for an account

     Create a fee for an existing credit account.

    Args:
        account_token (str):
        body (AccountFeeReq): Contains information relevant to creating an account fee.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountFeeResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: AccountFeeReq,
) -> Response[AccountFeeResponse | Error]:
    """Create fee for an account

     Create a fee for an existing credit account.

    Args:
        account_token (str):
        body (AccountFeeReq): Contains information relevant to creating an account fee.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountFeeResponse | Error]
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
    client: AuthenticatedClient | Client,
    body: AccountFeeReq,
) -> AccountFeeResponse | Error | None:
    """Create fee for an account

     Create a fee for an existing credit account.

    Args:
        account_token (str):
        body (AccountFeeReq): Contains information relevant to creating an account fee.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountFeeResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            body=body,
        )
    ).parsed
