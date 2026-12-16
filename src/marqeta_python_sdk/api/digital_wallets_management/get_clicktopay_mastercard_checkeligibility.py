from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.click_to_pay_check_eligibility_response import ClickToPayCheckEligibilityResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    bin_prefix: str,
    include_asset: bool | Unset = False,
    req_sys_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    params: dict[str, Any] = {}

    params["bin_prefix"] = bin_prefix

    params["include_asset"] = include_asset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/clicktopay/mastercard/checkeligibility",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ClickToPayCheckEligibilityResponse | None:
    if response.status_code == 200:
        response_200 = ClickToPayCheckEligibilityResponse.from_dict(response.json())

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
) -> Response[Any | ClickToPayCheckEligibilityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    bin_prefix: str,
    include_asset: bool | Unset = False,
    req_sys_id: str,
) -> Response[Any | ClickToPayCheckEligibilityResponse]:
    """Check eligibility for Click to Pay for Mastercard

     Use this endpoint to check if a provided BIN prefix is eligible for Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        bin_prefix (str):
        include_asset (bool | Unset):  Default: False.
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClickToPayCheckEligibilityResponse]
    """

    kwargs = _get_kwargs(
        bin_prefix=bin_prefix,
        include_asset=include_asset,
        req_sys_id=req_sys_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    bin_prefix: str,
    include_asset: bool | Unset = False,
    req_sys_id: str,
) -> Any | ClickToPayCheckEligibilityResponse | None:
    """Check eligibility for Click to Pay for Mastercard

     Use this endpoint to check if a provided BIN prefix is eligible for Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        bin_prefix (str):
        include_asset (bool | Unset):  Default: False.
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClickToPayCheckEligibilityResponse
    """

    return sync_detailed(
        client=client,
        bin_prefix=bin_prefix,
        include_asset=include_asset,
        req_sys_id=req_sys_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    bin_prefix: str,
    include_asset: bool | Unset = False,
    req_sys_id: str,
) -> Response[Any | ClickToPayCheckEligibilityResponse]:
    """Check eligibility for Click to Pay for Mastercard

     Use this endpoint to check if a provided BIN prefix is eligible for Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        bin_prefix (str):
        include_asset (bool | Unset):  Default: False.
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClickToPayCheckEligibilityResponse]
    """

    kwargs = _get_kwargs(
        bin_prefix=bin_prefix,
        include_asset=include_asset,
        req_sys_id=req_sys_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    bin_prefix: str,
    include_asset: bool | Unset = False,
    req_sys_id: str,
) -> Any | ClickToPayCheckEligibilityResponse | None:
    """Check eligibility for Click to Pay for Mastercard

     Use this endpoint to check if a provided BIN prefix is eligible for Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        bin_prefix (str):
        include_asset (bool | Unset):  Default: False.
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClickToPayCheckEligibilityResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            bin_prefix=bin_prefix,
            include_asset=include_asset,
            req_sys_id=req_sys_id,
        )
    ).parsed
