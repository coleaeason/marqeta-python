from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_user_response import AccountUserResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    user_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accountusers/{user_token}".format(
            user_token=quote(str(user_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountUserResponse | Error:
    if response.status_code == 200:
        response_200 = AccountUserResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountUserResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[AccountUserResponse | Error]:
    """Retrieve user

     Retrieve a user's account information.

    Args:
        user_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountUserResponse | Error]
    """

    kwargs = _get_kwargs(
        user_token=user_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_token: str,
    *,
    client: AuthenticatedClient,
) -> AccountUserResponse | Error | None:
    """Retrieve user

     Retrieve a user's account information.

    Args:
        user_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountUserResponse | Error
    """

    return sync_detailed(
        user_token=user_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    user_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[AccountUserResponse | Error]:
    """Retrieve user

     Retrieve a user's account information.

    Args:
        user_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountUserResponse | Error]
    """

    kwargs = _get_kwargs(
        user_token=user_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_token: str,
    *,
    client: AuthenticatedClient,
) -> AccountUserResponse | Error | None:
    """Retrieve user

     Retrieve a user's account information.

    Args:
        user_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountUserResponse | Error
    """

    return (
        await asyncio_detailed(
            user_token=user_token,
            client=client,
        )
    ).parsed
