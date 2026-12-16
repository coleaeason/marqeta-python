from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.visa_click_to_pay_status_response import VisaClickToPayStatusResponse
from ...types import Response


def _get_kwargs(
    request_trace_id: str,
    *,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["external-consumer-id-owner-bid"] = external_consumer_id_owner_bid

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/clicktopay/visa/status/{request_trace_id}".format(
            request_trace_id=quote(str(request_trace_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | VisaClickToPayStatusResponse | None:
    if response.status_code == 200:
        response_200 = VisaClickToPayStatusResponse.from_dict(response.json())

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
) -> Response[Any | VisaClickToPayStatusResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Response[Any | VisaClickToPayStatusResponse]:
    """Retrieve Click to Pay for Visa request status

     Use this endpoint to return the status of a Click to Pay for Visa request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        request_trace_id (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VisaClickToPayStatusResponse]
    """

    kwargs = _get_kwargs(
        request_trace_id=request_trace_id,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Any | VisaClickToPayStatusResponse | None:
    """Retrieve Click to Pay for Visa request status

     Use this endpoint to return the status of a Click to Pay for Visa request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        request_trace_id (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VisaClickToPayStatusResponse
    """

    return sync_detailed(
        request_trace_id=request_trace_id,
        client=client,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    ).parsed


async def asyncio_detailed(
    request_trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Response[Any | VisaClickToPayStatusResponse]:
    """Retrieve Click to Pay for Visa request status

     Use this endpoint to return the status of a Click to Pay for Visa request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        request_trace_id (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | VisaClickToPayStatusResponse]
    """

    kwargs = _get_kwargs(
        request_trace_id=request_trace_id,
        req_sys_id=req_sys_id,
        external_consumer_id_owner_bid=external_consumer_id_owner_bid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    external_consumer_id_owner_bid: str,
) -> Any | VisaClickToPayStatusResponse | None:
    """Retrieve Click to Pay for Visa request status

     Use this endpoint to return the status of a Click to Pay for Visa request.

    For more information about this ecommerce checkout solution, see <</developer-guides/digital-
    wallets-and-tokenization/#_click_to_pay, Click to Pay>>.

    Args:
        request_trace_id (str):
        req_sys_id (str):
        external_consumer_id_owner_bid (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | VisaClickToPayStatusResponse
    """

    return (
        await asyncio_detailed(
            request_trace_id=request_trace_id,
            client=client,
            req_sys_id=req_sys_id,
            external_consumer_id_owner_bid=external_consumer_id_owner_bid,
        )
    ).parsed
