from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.visa_click_to_pay_response import VisaClickToPayResponse
from ...types import Response


def _get_kwargs(
    card_token: str,
    *,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["external-consumer-id-owner-bid"] = external_consumer_id_owner_bid

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/digitalwallets/clicktopay/visa/cards/{card_token}".format(
            card_token=quote(str(card_token), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | VisaClickToPayResponse | None:
    if response.status_code == 202:
        response_202 = VisaClickToPayResponse.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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
) -> Response[Any | VisaClickToPayResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Response[Any | VisaClickToPayResponse]:
    """Delete card information for Click to Pay for Visa

     Use this endpoint to delete card information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        card_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VisaClickToPayResponse]
    """

    kwargs = _get_kwargs(
        card_token=card_token,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Any | VisaClickToPayResponse | None:
    """Delete card information for Click to Pay for Visa

     Use this endpoint to delete card information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        card_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VisaClickToPayResponse
    """

    return sync_detailed(
        card_token=card_token,
        client=client,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    ).parsed


async def asyncio_detailed(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Response[Any | VisaClickToPayResponse]:
    """Delete card information for Click to Pay for Visa

     Use this endpoint to delete card information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        card_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VisaClickToPayResponse]
    """

    kwargs = _get_kwargs(
        card_token=card_token,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    card_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Any | VisaClickToPayResponse | None:
    """Delete card information for Click to Pay for Visa

     Use this endpoint to delete card information for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        card_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VisaClickToPayResponse
    """

    return (
        await asyncio_detailed(
            card_token=card_token,
            client=client,
            req_sys_id=req_sys_id,
            external_consumer_id_owner_bid=external_consumer_id_owner_bid,
        )
    ).parsed
