from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.card_holder_address_update_model import CardHolderAddressUpdateModel
from ...models.cardholder_address_response import CardholderAddressResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    funding_source_address_token: str,
    *,
    body: CardHolderAddressUpdateModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/fundingsources/addresses/{funding_source_address_token}".format(
            funding_source_address_token=quote(str(funding_source_address_token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CardholderAddressResponse | None:
    if response.status_code == 200:
        response_200 = CardholderAddressResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CardholderAddressResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    funding_source_address_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderAddressUpdateModel | Unset = UNSET,
) -> Response[Any | CardholderAddressResponse]:
    """Updates the account holder address for a funding source

    Args:
        funding_source_address_token (str):
        body (CardHolderAddressUpdateModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardholderAddressResponse]
    """

    kwargs = _get_kwargs(
        funding_source_address_token=funding_source_address_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    funding_source_address_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderAddressUpdateModel | Unset = UNSET,
) -> Any | CardholderAddressResponse | None:
    """Updates the account holder address for a funding source

    Args:
        funding_source_address_token (str):
        body (CardHolderAddressUpdateModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardholderAddressResponse
    """

    return sync_detailed(
        funding_source_address_token=funding_source_address_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    funding_source_address_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderAddressUpdateModel | Unset = UNSET,
) -> Response[Any | CardholderAddressResponse]:
    """Updates the account holder address for a funding source

    Args:
        funding_source_address_token (str):
        body (CardHolderAddressUpdateModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CardholderAddressResponse]
    """

    kwargs = _get_kwargs(
        funding_source_address_token=funding_source_address_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    funding_source_address_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: CardHolderAddressUpdateModel | Unset = UNSET,
) -> Any | CardholderAddressResponse | None:
    """Updates the account holder address for a funding source

    Args:
        funding_source_address_token (str):
        body (CardHolderAddressUpdateModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CardholderAddressResponse
    """

    return (
        await asyncio_detailed(
            funding_source_address_token=funding_source_address_token,
            client=client,
            body=body,
        )
    ).parsed
