from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.direct_deposit_account_response import DirectDepositAccountResponse
from ...types import Response


def _get_kwargs(
    account_number: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/depositaccounts/account/{account_number}/user".format(
            account_number=quote(str(account_number), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DirectDepositAccountResponse | None:
    if response.status_code == 200:
        response_200 = DirectDepositAccountResponse.from_dict(response.json())

        return response_200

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
) -> Response[Any | DirectDepositAccountResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_number: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DirectDepositAccountResponse]:
    """Get User for Plain Text Account Number

    Args:
        account_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositAccountResponse]
    """

    kwargs = _get_kwargs(
        account_number=account_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_number: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DirectDepositAccountResponse | None:
    """Get User for Plain Text Account Number

    Args:
        account_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositAccountResponse
    """

    return sync_detailed(
        account_number=account_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_number: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | DirectDepositAccountResponse]:
    """Get User for Plain Text Account Number

    Args:
        account_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositAccountResponse]
    """

    kwargs = _get_kwargs(
        account_number=account_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_number: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | DirectDepositAccountResponse | None:
    """Get User for Plain Text Account Number

    Args:
        account_number (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositAccountResponse
    """

    return (
        await asyncio_detailed(
            account_number=account_number,
            client=client,
        )
    ).parsed
