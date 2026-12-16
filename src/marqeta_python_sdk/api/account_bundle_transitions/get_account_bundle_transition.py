from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_bundle_transition_response import AccountBundleTransitionResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/bundletransitions/{token}".format(
            account_token=quote(str(account_token), safe=""),
            token=quote(str(token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountBundleTransitionResponse | Error:
    if response.status_code == 200:
        response_200 = AccountBundleTransitionResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountBundleTransitionResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> Response[AccountBundleTransitionResponse | Error]:
    """Retrieve account bundle transition

     Retrieve a bundle transition for a credit account.

    Args:
        account_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountBundleTransitionResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> AccountBundleTransitionResponse | Error | None:
    """Retrieve account bundle transition

     Retrieve a bundle transition for a credit account.

    Args:
        account_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountBundleTransitionResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        token=token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> Response[AccountBundleTransitionResponse | Error]:
    """Retrieve account bundle transition

     Retrieve a bundle transition for a credit account.

    Args:
        account_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountBundleTransitionResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    token: str,
    *,
    client: AuthenticatedClient,
) -> AccountBundleTransitionResponse | Error | None:
    """Retrieve account bundle transition

     Retrieve a bundle transition for a credit account.

    Args:
        account_token (str):
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountBundleTransitionResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            token=token,
            client=client,
        )
    ).parsed
