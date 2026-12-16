from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.visa_click_to_pay_get_user_data_response import VisaClickToPayGetUserDataResponse
from ...types import Response


def _get_kwargs(
    user_token: str,
    *,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["external-consumer-id-owner-bid"] = external_consumer_id_owner_bid

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/clicktopay/visa/getdata/{user_token}".format(
            user_token=quote(str(user_token), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | VisaClickToPayGetUserDataResponse | None:
    if response.status_code == 200:
        response_200 = VisaClickToPayGetUserDataResponse.from_dict(response.json())

        return response_200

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
) -> Response[Any | VisaClickToPayGetUserDataResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Response[Any | VisaClickToPayGetUserDataResponse]:
    """Retrieve user data for Click to Pay for Visa

     Use this endpoint to get user data for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        user_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VisaClickToPayGetUserDataResponse]
    """

    kwargs = _get_kwargs(
        user_token=user_token,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Any | VisaClickToPayGetUserDataResponse | None:
    """Retrieve user data for Click to Pay for Visa

     Use this endpoint to get user data for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        user_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VisaClickToPayGetUserDataResponse
    """

    return sync_detailed(
        user_token=user_token,
        client=client,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    ).parsed


async def asyncio_detailed(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Response[Any | VisaClickToPayGetUserDataResponse]:
    """Retrieve user data for Click to Pay for Visa

     Use this endpoint to get user data for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        user_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VisaClickToPayGetUserDataResponse]
    """

    kwargs = _get_kwargs(
        user_token=user_token,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Any | VisaClickToPayGetUserDataResponse | None:
    """Retrieve user data for Click to Pay for Visa

     Use this endpoint to get user data for Click to Pay for Visa.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        user_token (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VisaClickToPayGetUserDataResponse
    """

    return (
        await asyncio_detailed(
            user_token=user_token,
            client=client,
            req_sys_id=req_sys_id,
            external_consumer_id_owner_bid=external_consumer_id_owner_bid,
        )
    ).parsed
