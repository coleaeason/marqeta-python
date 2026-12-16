from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_signup_bonus_progress_response import AccountSignupBonusProgressResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/signupbonusprogress".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountSignupBonusProgressResponse | Error:
    if response.status_code == 200:
        response_200 = AccountSignupBonusProgressResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountSignupBonusProgressResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[AccountSignupBonusProgressResponse | Error]:
    """Retrieve account signup bonus progress.

     Retrieve the signup bonus progress, including the bonus amount and the remaining amount to be
    earned.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountSignupBonusProgressResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> AccountSignupBonusProgressResponse | Error | None:
    """Retrieve account signup bonus progress.

     Retrieve the signup bonus progress, including the bonus amount and the remaining amount to be
    earned.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountSignupBonusProgressResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[AccountSignupBonusProgressResponse | Error]:
    """Retrieve account signup bonus progress.

     Retrieve the signup bonus progress, including the bonus amount and the remaining amount to be
    earned.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountSignupBonusProgressResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
) -> AccountSignupBonusProgressResponse | Error | None:
    """Retrieve account signup bonus progress.

     Retrieve the signup bonus progress, including the bonus amount and the remaining amount to be
    earned.

    Args:
        account_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountSignupBonusProgressResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
        )
    ).parsed
