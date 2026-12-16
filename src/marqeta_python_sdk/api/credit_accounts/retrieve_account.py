from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_response import AccountResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    effective_fee_schedule_only: bool | Unset = False,
    light_response: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["effective_fee_schedule_only"] = effective_fee_schedule_only

    params["light_response"] = light_response

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountResponse | Error:
    if response.status_code == 200:
        response_200 = AccountResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountResponse | Error]:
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
    effective_fee_schedule_only: bool | Unset = False,
    light_response: bool | Unset = False,
) -> Response[AccountResponse | Error]:
    """Retrieve account

     Retrieve a credit account.

    Args:
        account_token (str):
        effective_fee_schedule_only (bool | Unset):  Default: False.
        light_response (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        effective_fee_schedule_only=effective_fee_schedule_only,
        light_response=light_response,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
    effective_fee_schedule_only: bool | Unset = False,
    light_response: bool | Unset = False,
) -> AccountResponse | Error | None:
    """Retrieve account

     Retrieve a credit account.

    Args:
        account_token (str):
        effective_fee_schedule_only (bool | Unset):  Default: False.
        light_response (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        effective_fee_schedule_only=effective_fee_schedule_only,
        light_response=light_response,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    effective_fee_schedule_only: bool | Unset = False,
    light_response: bool | Unset = False,
) -> Response[AccountResponse | Error]:
    """Retrieve account

     Retrieve a credit account.

    Args:
        account_token (str):
        effective_fee_schedule_only (bool | Unset):  Default: False.
        light_response (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        effective_fee_schedule_only=effective_fee_schedule_only,
        light_response=light_response,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    effective_fee_schedule_only: bool | Unset = False,
    light_response: bool | Unset = False,
) -> AccountResponse | Error | None:
    """Retrieve account

     Retrieve a credit account.

    Args:
        account_token (str):
        effective_fee_schedule_only (bool | Unset):  Default: False.
        light_response (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            effective_fee_schedule_only=effective_fee_schedule_only,
            light_response=light_response,
        )
    ).parsed
