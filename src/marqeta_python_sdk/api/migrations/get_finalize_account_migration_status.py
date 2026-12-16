from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.finalize_migration_status_response import FinalizeMigrationStatusResponse
from ...types import Response


def _get_kwargs(
    account_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/migrations/accounts/{account_token}/finalize".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | FinalizeMigrationStatusResponse:
    if response.status_code == 200:
        response_200 = FinalizeMigrationStatusResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | FinalizeMigrationStatusResponse]:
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
) -> Response[Error | FinalizeMigrationStatusResponse]:
    """Get finalize status

     Called to retrieve the finalize status of a migrated account

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FinalizeMigrationStatusResponse]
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
) -> Error | FinalizeMigrationStatusResponse | None:
    """Get finalize status

     Called to retrieve the finalize status of a migrated account

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FinalizeMigrationStatusResponse
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | FinalizeMigrationStatusResponse]:
    """Get finalize status

     Called to retrieve the finalize status of a migrated account

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FinalizeMigrationStatusResponse]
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
) -> Error | FinalizeMigrationStatusResponse | None:
    """Get finalize status

     Called to retrieve the finalize status of a migrated account

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FinalizeMigrationStatusResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
        )
    ).parsed
