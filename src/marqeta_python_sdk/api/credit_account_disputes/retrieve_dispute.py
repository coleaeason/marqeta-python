from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.dispute_response import DisputeResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    dispute_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/disputes/{dispute_token}".format(
            account_token=quote(str(account_token), safe=""),
            dispute_token=quote(str(dispute_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DisputeResponse | Error:
    if response.status_code == 200:
        response_200 = DisputeResponse.from_dict(response.json())

        return response_200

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
    dispute_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[DisputeResponse | Error]:
    """Retrieve account dispute

     Retrieve a dispute from a credit account.

    Args:
        account_token (str):
        dispute_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        dispute_token=dispute_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
) -> DisputeResponse | Error | None:
    """Retrieve account dispute

     Retrieve a dispute from a credit account.

    Args:
        account_token (str):
        dispute_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        dispute_token=dispute_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[DisputeResponse | Error]:
    """Retrieve account dispute

     Retrieve a dispute from a credit account.

    Args:
        account_token (str):
        dispute_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DisputeResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        dispute_token=dispute_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    dispute_token: str,
    *,
    client: AuthenticatedClient,
) -> DisputeResponse | Error | None:
    """Retrieve account dispute

     Retrieve a dispute from a credit account.

    Args:
        account_token (str):
        dispute_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DisputeResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            dispute_token=dispute_token,
            client=client,
        )
    ).parsed
