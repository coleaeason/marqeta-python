from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.statement_interest_charges_page import StatementInterestChargesPage
from ...types import Response


def _get_kwargs(
    account_token: str,
    statement_summary_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/statements/{statement_summary_token}/interestcharges".format(
            account_token=quote(str(account_token), safe=""),
            statement_summary_token=quote(str(statement_summary_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | StatementInterestChargesPage:
    if response.status_code == 200:
        response_200 = StatementInterestChargesPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | StatementInterestChargesPage]:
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
) -> Response[Error | StatementInterestChargesPage]:
    """Retrieve account statement interest charges

     Retrieve the interest charges on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StatementInterestChargesPage]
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
) -> Error | StatementInterestChargesPage | None:
    """Retrieve account statement interest charges

     Retrieve the interest charges on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StatementInterestChargesPage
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
) -> Response[Error | StatementInterestChargesPage]:
    """Retrieve account statement interest charges

     Retrieve the interest charges on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StatementInterestChargesPage]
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
) -> Error | StatementInterestChargesPage | None:
    """Retrieve account statement interest charges

     Retrieve the interest charges on a credit account's statement summary.

    Args:
        account_token (str):
        statement_summary_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StatementInterestChargesPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            statement_summary_token=statement_summary_token,
            client=client,
        )
    ).parsed
