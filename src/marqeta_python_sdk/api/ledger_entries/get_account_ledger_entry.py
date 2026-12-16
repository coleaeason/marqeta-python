from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.ledger_entry import LedgerEntry
from ...types import Response


def _get_kwargs(
    account_token: str,
    ledger_entry_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/ledgerentries/{ledger_entry_token}".format(
            account_token=quote(str(account_token), safe=""),
            ledger_entry_token=quote(str(ledger_entry_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | LedgerEntry:
    if response.status_code == 200:
        response_200 = LedgerEntry.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | LedgerEntry]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    ledger_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | LedgerEntry]:
    """Retrieve account ledger entry

     Retrieve a ledger entry for a credit account.

    Args:
        account_token (str):
        ledger_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LedgerEntry]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        ledger_entry_token=ledger_entry_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    ledger_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | LedgerEntry | None:
    """Retrieve account ledger entry

     Retrieve a ledger entry for a credit account.

    Args:
        account_token (str):
        ledger_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LedgerEntry
    """

    return sync_detailed(
        account_token=account_token,
        ledger_entry_token=ledger_entry_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    ledger_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | LedgerEntry]:
    """Retrieve account ledger entry

     Retrieve a ledger entry for a credit account.

    Args:
        account_token (str):
        ledger_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LedgerEntry]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        ledger_entry_token=ledger_entry_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    ledger_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | LedgerEntry | None:
    """Retrieve account ledger entry

     Retrieve a ledger entry for a credit account.

    Args:
        account_token (str):
        ledger_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LedgerEntry
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            ledger_entry_token=ledger_entry_token,
            client=client,
        )
    ).parsed
