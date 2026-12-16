from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.velocity_control_balance_page import VelocityControlBalancePage
from ...types import Response


def _get_kwargs(
    card_group_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/velocitycontrols/cardgroup/{card_group_token}/available".format(
            card_group_token=quote(str(card_group_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | VelocityControlBalancePage:
    if response.status_code == 200:
        response_200 = VelocityControlBalancePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | VelocityControlBalancePage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    card_group_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | VelocityControlBalancePage]:
    """List Velocity Controls Card Group Balances

     Get a list of all Velocity Controls Card Group Balances in the program

    Args:
        card_group_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VelocityControlBalancePage]
    """

    kwargs = _get_kwargs(
        card_group_token=card_group_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    card_group_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | VelocityControlBalancePage | None:
    """List Velocity Controls Card Group Balances

     Get a list of all Velocity Controls Card Group Balances in the program

    Args:
        card_group_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VelocityControlBalancePage
    """

    return sync_detailed(
        card_group_token=card_group_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    card_group_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | VelocityControlBalancePage]:
    """List Velocity Controls Card Group Balances

     Get a list of all Velocity Controls Card Group Balances in the program

    Args:
        card_group_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VelocityControlBalancePage]
    """

    kwargs = _get_kwargs(
        card_group_token=card_group_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    card_group_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | VelocityControlBalancePage | None:
    """List Velocity Controls Card Group Balances

     Get a list of all Velocity Controls Card Group Balances in the program

    Args:
        card_group_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VelocityControlBalancePage
    """

    return (
        await asyncio_detailed(
            card_group_token=card_group_token,
            client=client,
        )
    ).parsed
