from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_fee_response import AccountFeeResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    fee_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/fees/{fee_token}".format(
            account_token=quote(str(account_token), safe=""),
            fee_token=quote(str(fee_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountFeeResponse | Error:
    if response.status_code == 200:
        response_200 = AccountFeeResponse.from_dict(response.json())

        return response_200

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
    fee_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AccountFeeResponse | Error]:
    """Retrieve account fee

     Retrieve a fee for a credit account.

    Args:
        account_token (str):
        fee_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountFeeResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        fee_token=fee_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    fee_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> AccountFeeResponse | Error | None:
    """Retrieve account fee

     Retrieve a fee for a credit account.

    Args:
        account_token (str):
        fee_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountFeeResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        fee_token=fee_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    fee_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AccountFeeResponse | Error]:
    """Retrieve account fee

     Retrieve a fee for a credit account.

    Args:
        account_token (str):
        fee_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountFeeResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        fee_token=fee_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    fee_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> AccountFeeResponse | Error | None:
    """Retrieve account fee

     Retrieve a fee for a credit account.

    Args:
        account_token (str):
        fee_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountFeeResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            fee_token=fee_token,
            client=client,
        )
    ).parsed
