from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.click_to_pay_status_response import ClickToPayStatusResponse
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    req_sys_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/clicktopay/mastercard/status/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ClickToPayStatusResponse | None:
    if response.status_code == 200:
        response_200 = ClickToPayStatusResponse.from_dict(response.json())

        return response_200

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
) -> Response[Any | ClickToPayStatusResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
) -> Response[Any | ClickToPayStatusResponse]:
    """Retrieve Click to Pay for Mastercard enrollment status

     Use this endpoint to return the status of a specific Click to Pay for Mastercard request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        token (str):
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClickToPayStatusResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        req_sys_id=req_sys_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
) -> Any | ClickToPayStatusResponse | None:
    """Retrieve Click to Pay for Mastercard enrollment status

     Use this endpoint to return the status of a specific Click to Pay for Mastercard request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        token (str):
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClickToPayStatusResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        req_sys_id=req_sys_id,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
) -> Response[Any | ClickToPayStatusResponse]:
    """Retrieve Click to Pay for Mastercard enrollment status

     Use this endpoint to return the status of a specific Click to Pay for Mastercard request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        token (str):
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClickToPayStatusResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        req_sys_id=req_sys_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
) -> Any | ClickToPayStatusResponse | None:
    """Retrieve Click to Pay for Mastercard enrollment status

     Use this endpoint to return the status of a specific Click to Pay for Mastercard request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        token (str):
        req_sys_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClickToPayStatusResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            req_sys_id=req_sys_id,
        )
    ).parsed
