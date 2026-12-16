from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.click_to_pay_enroll_request import ClickToPayEnrollRequest
from ...models.click_to_pay_enroll_response import ClickToPayEnrollResponse
from ...types import Response


def _get_kwargs(
    *,
    body: ClickToPayEnrollRequest,
    req_sys_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/clicktopay/mastercard/enroll",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ClickToPayEnrollResponse | None:
    if response.status_code == 201:
        response_201 = ClickToPayEnrollResponse.from_dict(response.json())

        return response_201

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
) -> Response[Any | ClickToPayEnrollResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClickToPayEnrollRequest,
    req_sys_id: str,
) -> Response[Any | ClickToPayEnrollResponse]:
    """Enroll a card to Click to Pay for Mastercard

     Use this endpoint to enroll a card in Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        req_sys_id (str):
        body (ClickToPayEnrollRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClickToPayEnrollResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ClickToPayEnrollRequest,
    req_sys_id: str,
) -> Any | ClickToPayEnrollResponse | None:
    """Enroll a card to Click to Pay for Mastercard

     Use this endpoint to enroll a card in Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        req_sys_id (str):
        body (ClickToPayEnrollRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClickToPayEnrollResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        req_sys_id=req_sys_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClickToPayEnrollRequest,
    req_sys_id: str,
) -> Response[Any | ClickToPayEnrollResponse]:
    """Enroll a card to Click to Pay for Mastercard

     Use this endpoint to enroll a card in Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        req_sys_id (str):
        body (ClickToPayEnrollRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClickToPayEnrollResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ClickToPayEnrollRequest,
    req_sys_id: str,
) -> Any | ClickToPayEnrollResponse | None:
    """Enroll a card to Click to Pay for Mastercard

     Use this endpoint to enroll a card in Click to Pay for Mastercard.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        req_sys_id (str):
        body (ClickToPayEnrollRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClickToPayEnrollResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            req_sys_id=req_sys_id,
        )
    ).parsed
