from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.dispute_create_req import DisputeCreateReq
from ...models.dispute_response import DisputeResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    *,
    body: DisputeCreateReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/disputes".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DisputeResponse | Error:
    if response.status_code == 201:
        response_201 = DisputeResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DisputeResponse | Error]:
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
    body: DisputeCreateReq,
) -> Response[DisputeResponse | Error]:
    """Create account dispute

     Create a dispute of a journal entry on a credit account.

    Args:
        account_token (str):
        body (DisputeCreateReq): Information about a transaction dispute creation request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeResponse | Error]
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
    body: DisputeCreateReq,
) -> DisputeResponse | Error | None:
    """Create account dispute

     Create a dispute of a journal entry on a credit account.

    Args:
        account_token (str):
        body (DisputeCreateReq): Information about a transaction dispute creation request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeResponse | Error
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
    body: DisputeCreateReq,
) -> Response[DisputeResponse | Error]:
    """Create account dispute

     Create a dispute of a journal entry on a credit account.

    Args:
        account_token (str):
        body (DisputeCreateReq): Information about a transaction dispute creation request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeResponse | Error]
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
    body: DisputeCreateReq,
) -> DisputeResponse | Error | None:
    """Create account dispute

     Create a dispute of a journal entry on a credit account.

    Args:
        account_token (str):
        body (DisputeCreateReq): Information about a transaction dispute creation request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            body=body,
        )
    ).parsed
