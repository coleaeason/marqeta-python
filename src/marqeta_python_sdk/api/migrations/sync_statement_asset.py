from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.migration_response import MigrationResponse
from ...models.sync_statement_asset_req import SyncStatementAssetReq
from ...types import Response


def _get_kwargs(
    account_token: str,
    statement_summary_token: str,
    *,
    body: SyncStatementAssetReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/migrations/accounts/{account_token}/statements/{statement_summary_token}/files".format(
            account_token=quote(str(account_token), safe=""),
            statement_summary_token=quote(str(statement_summary_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | MigrationResponse:
    if response.status_code == 200:
        response_200 = MigrationResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | MigrationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    body: SyncStatementAssetReq,
) -> Response[Error | MigrationResponse]:
    """Sync statement asset

     Sync a statement asset to a migrated statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):
        body (SyncStatementAssetReq):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MigrationResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    body: SyncStatementAssetReq,
) -> Error | MigrationResponse | None:
    """Sync statement asset

     Sync a statement asset to a migrated statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):
        body (SyncStatementAssetReq):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MigrationResponse
    """

    return sync_detailed(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    body: SyncStatementAssetReq,
) -> Response[Error | MigrationResponse]:
    """Sync statement asset

     Sync a statement asset to a migrated statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):
        body (SyncStatementAssetReq):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MigrationResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    body: SyncStatementAssetReq,
) -> Error | MigrationResponse | None:
    """Sync statement asset

     Sync a statement asset to a migrated statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):
        body (SyncStatementAssetReq):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MigrationResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            statement_summary_token=statement_summary_token,
            client=client,
            body=body,
        )
    ).parsed
