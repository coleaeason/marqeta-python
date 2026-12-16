from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.journal_entry import JournalEntry
from ...types import Response


def _get_kwargs(
    account_token: str,
    journal_entry_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/journalentries/{journal_entry_token}".format(
            account_token=quote(str(account_token), safe=""),
            journal_entry_token=quote(str(journal_entry_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | JournalEntry:
    if response.status_code == 200:
        response_200 = JournalEntry.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | JournalEntry]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    journal_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | JournalEntry]:
    """Retrieve account journal entry

     Retrieve a journal entry for a credit account.

    Args:
        account_token (str):
        journal_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JournalEntry]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        journal_entry_token=journal_entry_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    journal_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | JournalEntry | None:
    """Retrieve account journal entry

     Retrieve a journal entry for a credit account.

    Args:
        account_token (str):
        journal_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JournalEntry
    """

    return sync_detailed(
        account_token=account_token,
        journal_entry_token=journal_entry_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    journal_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | JournalEntry]:
    """Retrieve account journal entry

     Retrieve a journal entry for a credit account.

    Args:
        account_token (str):
        journal_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JournalEntry]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        journal_entry_token=journal_entry_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    journal_entry_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | JournalEntry | None:
    """Retrieve account journal entry

     Retrieve a journal entry for a credit account.

    Args:
        account_token (str):
        journal_entry_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JournalEntry
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            journal_entry_token=journal_entry_token,
            client=client,
        )
    ).parsed
