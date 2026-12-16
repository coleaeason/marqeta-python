from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_and_document_asset_type import AccountAndDocumentAssetType
from ...models.account_document_response import AccountDocumentResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    document_type: AccountAndDocumentAssetType,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/documents/{document_type}".format(
            account_token=quote(str(account_token), safe=""),
            document_type=quote(str(document_type), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountDocumentResponse | Error:
    if response.status_code == 200:
        response_200 = AccountDocumentResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountDocumentResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    document_type: AccountAndDocumentAssetType,
    *,
    client: AuthenticatedClient,
) -> Response[AccountDocumentResponse | Error]:
    """Retrieve document

     Retrieve a specific type of document on a credit account.

    Args:
        account_token (str):
        document_type (AccountAndDocumentAssetType): Type of document.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDocumentResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        document_type=document_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    document_type: AccountAndDocumentAssetType,
    *,
    client: AuthenticatedClient,
) -> AccountDocumentResponse | Error | None:
    """Retrieve document

     Retrieve a specific type of document on a credit account.

    Args:
        account_token (str):
        document_type (AccountAndDocumentAssetType): Type of document.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDocumentResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        document_type=document_type,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    document_type: AccountAndDocumentAssetType,
    *,
    client: AuthenticatedClient,
) -> Response[AccountDocumentResponse | Error]:
    """Retrieve document

     Retrieve a specific type of document on a credit account.

    Args:
        account_token (str):
        document_type (AccountAndDocumentAssetType): Type of document.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountDocumentResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        document_type=document_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    document_type: AccountAndDocumentAssetType,
    *,
    client: AuthenticatedClient,
) -> AccountDocumentResponse | Error | None:
    """Retrieve document

     Retrieve a specific type of document on a credit account.

    Args:
        account_token (str):
        document_type (AccountAndDocumentAssetType): Type of document.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountDocumentResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            document_type=document_type,
            client=client,
        )
    ).parsed
