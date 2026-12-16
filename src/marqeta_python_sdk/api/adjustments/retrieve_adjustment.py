from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_adjustment_response import AccountAdjustmentResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    adjustment_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/adjustments/{adjustment_token}".format(
            account_token=quote(str(account_token), safe=""),
            adjustment_token=quote(str(adjustment_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountAdjustmentResponse | Error:
    if response.status_code == 200:
        response_200 = AccountAdjustmentResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountAdjustmentResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    adjustment_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AccountAdjustmentResponse | Error]:
    """Retrieve account adjustment

     Retrieve an adjustment for a credit account.

    Args:
        account_token (str):
        adjustment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAdjustmentResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        adjustment_token=adjustment_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    adjustment_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> AccountAdjustmentResponse | Error | None:
    """Retrieve account adjustment

     Retrieve an adjustment for a credit account.

    Args:
        account_token (str):
        adjustment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAdjustmentResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        adjustment_token=adjustment_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    adjustment_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AccountAdjustmentResponse | Error]:
    """Retrieve account adjustment

     Retrieve an adjustment for a credit account.

    Args:
        account_token (str):
        adjustment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAdjustmentResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        adjustment_token=adjustment_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    adjustment_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> AccountAdjustmentResponse | Error | None:
    """Retrieve account adjustment

     Retrieve an adjustment for a credit account.

    Args:
        account_token (str):
        adjustment_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAdjustmentResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            adjustment_token=adjustment_token,
            client=client,
        )
    ).parsed
