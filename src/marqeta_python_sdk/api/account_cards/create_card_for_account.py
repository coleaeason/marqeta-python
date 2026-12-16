from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.create_card_for_account_body import CreateCardForAccountBody
from ...models.credit_card_response import CreditCardResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    account_token: str,
    *,
    body: CreateCardForAccountBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/accounts/{account_token}/cards".format(
            account_token=quote(str(account_token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreditCardResponse | Error:
    if response.status_code == 201:
        response_201 = CreditCardResponse.from_dict(response.json())

        return response_201

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreditCardResponse | Error]:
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
    body: CreateCardForAccountBody,
) -> Response[CreditCardResponse | Error]:
    """Create account card

     Create a credit card for an existing credit account.

    [NOTE]
    You can ship cards to an address different from the <</core-api/users, user>> address.
    After creating a card, send a `PUT` request to the `/cards` endpoint with the new address in the
    `fulfillment.shipping` object.
    For more, see <</core-api/cards#putCardsToken, Update card>>.

    Args:
        account_token (str):
        body (CreateCardForAccountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreditCardResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
    body: CreateCardForAccountBody,
) -> CreditCardResponse | Error | None:
    """Create account card

     Create a credit card for an existing credit account.

    [NOTE]
    You can ship cards to an address different from the <</core-api/users, user>> address.
    After creating a card, send a `PUT` request to the `/cards` endpoint with the new address in the
    `fulfillment.shipping` object.
    For more, see <</core-api/cards#putCardsToken, Update card>>.

    Args:
        account_token (str):
        body (CreateCardForAccountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreditCardResponse | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    body: CreateCardForAccountBody,
) -> Response[CreditCardResponse | Error]:
    """Create account card

     Create a credit card for an existing credit account.

    [NOTE]
    You can ship cards to an address different from the <</core-api/users, user>> address.
    After creating a card, send a `PUT` request to the `/cards` endpoint with the new address in the
    `fulfillment.shipping` object.
    For more, see <</core-api/cards#putCardsToken, Update card>>.

    Args:
        account_token (str):
        body (CreateCardForAccountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreditCardResponse | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    body: CreateCardForAccountBody,
) -> CreditCardResponse | Error | None:
    """Create account card

     Create a credit card for an existing credit account.

    [NOTE]
    You can ship cards to an address different from the <</core-api/users, user>> address.
    After creating a card, send a `PUT` request to the `/cards` endpoint with the new address in the
    `fulfillment.shipping` object.
    For more, see <</core-api/cards#putCardsToken, Update card>>.

    Args:
        account_token (str):
        body (CreateCardForAccountBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreditCardResponse | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            body=body,
        )
    ).parsed
