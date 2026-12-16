from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delinquency_state_response import DelinquencyStateResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/delinquencystate".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DelinquencyStateResponse | Error:
    if response.status_code == 200:
        response_200 = DelinquencyStateResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DelinquencyStateResponse | Error]:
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
) -> Response[DelinquencyStateResponse | Error]:
    """Retrieve delinquency state

     Retrieve details of the current delinquency state of a credit account.

    An account is delinquent when it is past due on payments and current when it is up to date on
    payments.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DelinquencyStateResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> DelinquencyStateResponse | Error | None:
    """Retrieve delinquency state

     Retrieve details of the current delinquency state of a credit account.

    An account is delinquent when it is past due on payments and current when it is up to date on
    payments.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DelinquencyStateResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[DelinquencyStateResponse | Error]:
    """Retrieve delinquency state

     Retrieve details of the current delinquency state of a credit account.

    An account is delinquent when it is past due on payments and current when it is up to date on
    payments.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DelinquencyStateResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> DelinquencyStateResponse | Error | None:
    """Retrieve delinquency state

     Retrieve details of the current delinquency state of a credit account.

    An account is delinquent when it is past due on payments and current when it is up to date on
    payments.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DelinquencyStateResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
        )
    ).parsed
