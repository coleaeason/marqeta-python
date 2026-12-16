from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.linked_account_balance_response import LinkedAccountBalanceResponse
from ...types import Response


def _get_kwargs(
    funding_source_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/fundingsources/ach/partner/{funding_source_token}/balance".format(
            funding_source_token=quote(str(funding_source_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | LinkedAccountBalanceResponse | None:
    if response.status_code == 200:
        response_200 = LinkedAccountBalanceResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | LinkedAccountBalanceResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | LinkedAccountBalanceResponse]:
    """Retrieves a linked funding source balance from a partner

    Args:
        funding_source_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LinkedAccountBalanceResponse]
    """

    kwargs = _get_kwargs(
        funding_source_token=funding_source_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | LinkedAccountBalanceResponse | None:
    """Retrieves a linked funding source balance from a partner

    Args:
        funding_source_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LinkedAccountBalanceResponse
    """

    return sync_detailed(
        funding_source_token=funding_source_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | LinkedAccountBalanceResponse]:
    """Retrieves a linked funding source balance from a partner

    Args:
        funding_source_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LinkedAccountBalanceResponse]
    """

    kwargs = _get_kwargs(
        funding_source_token=funding_source_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    funding_source_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | LinkedAccountBalanceResponse | None:
    """Retrieves a linked funding source balance from a partner

    Args:
        funding_source_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LinkedAccountBalanceResponse
    """

    return (
        await asyncio_detailed(
            funding_source_token=funding_source_token,
            client=client,
        )
    ).parsed
