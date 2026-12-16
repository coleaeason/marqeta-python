from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.statement_reward import StatementReward
from ...types import Response


def _get_kwargs(
    account_token: str,
    statement_summary_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/statements/{statement_summary_token}/rewards".format(
            account_token=quote(str(account_token), safe=""),
            statement_summary_token=quote(str(statement_summary_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | StatementReward:
    if response.status_code == 200:
        response_200 = StatementReward.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | StatementReward]:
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
) -> Response[Error | StatementReward]:
    """Retrieve account statement rewards

     Retrieve the rewards on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StatementReward]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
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
) -> Error | StatementReward | None:
    """Retrieve account statement rewards

     Retrieve the rewards on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StatementReward
    """

    return sync_detailed(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | StatementReward]:
    """Retrieve account statement rewards

     Retrieve the rewards on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StatementReward]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | StatementReward | None:
    """Retrieve account statement rewards

     Retrieve the rewards on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StatementReward
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            statement_summary_token=statement_summary_token,
            client=client,
        )
    ).parsed
