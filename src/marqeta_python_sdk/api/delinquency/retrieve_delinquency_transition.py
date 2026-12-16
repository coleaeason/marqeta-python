from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.delinquency_transition_response import DelinquencyTransitionResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    delinquency_transition_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/delinquencystate/transitions/{delinquency_transition_token}".format(
            account_token=quote(str(account_token), safe=""),
            delinquency_transition_token=quote(str(delinquency_transition_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DelinquencyTransitionResponse | Error:
    if response.status_code == 200:
        response_200 = DelinquencyTransitionResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DelinquencyTransitionResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    delinquency_transition_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[DelinquencyTransitionResponse | Error]:
    """Retrieve delinquency state transition

     Retrieve a specific delinquency state transition on a credit account.

    A delinquency state transition occurs when an account's delinquency state transitions between
    delinquent and current.
    An account becomes delinquent when it falls behind on payments and becomes current when payments are
    made up to date.

    Args:
        account_token (str):
        delinquency_transition_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DelinquencyTransitionResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        delinquency_transition_token=delinquency_transition_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    delinquency_transition_token: str,
    *,
    client: AuthenticatedClient,
) -> DelinquencyTransitionResponse | Error | None:
    """Retrieve delinquency state transition

     Retrieve a specific delinquency state transition on a credit account.

    A delinquency state transition occurs when an account's delinquency state transitions between
    delinquent and current.
    An account becomes delinquent when it falls behind on payments and becomes current when payments are
    made up to date.

    Args:
        account_token (str):
        delinquency_transition_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DelinquencyTransitionResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        delinquency_transition_token=delinquency_transition_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    delinquency_transition_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[DelinquencyTransitionResponse | Error]:
    """Retrieve delinquency state transition

     Retrieve a specific delinquency state transition on a credit account.

    A delinquency state transition occurs when an account's delinquency state transitions between
    delinquent and current.
    An account becomes delinquent when it falls behind on payments and becomes current when payments are
    made up to date.

    Args:
        account_token (str):
        delinquency_transition_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DelinquencyTransitionResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        delinquency_transition_token=delinquency_transition_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    delinquency_transition_token: str,
    *,
    client: AuthenticatedClient,
) -> DelinquencyTransitionResponse | Error | None:
    """Retrieve delinquency state transition

     Retrieve a specific delinquency state transition on a credit account.

    A delinquency state transition occurs when an account's delinquency state transitions between
    delinquent and current.
    An account becomes delinquent when it falls behind on payments and becomes current when payments are
    made up to date.

    Args:
        account_token (str):
        delinquency_transition_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DelinquencyTransitionResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            delinquency_transition_token=delinquency_transition_token,
            client=client,
        )
    ).parsed
