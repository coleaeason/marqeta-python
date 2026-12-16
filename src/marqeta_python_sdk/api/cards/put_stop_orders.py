from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stop_order_response import StopOrderResponse
from ...models.stop_order_update_request import StopOrderUpdateRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    stop_order_token: str,
    *,
    body: StopOrderUpdateRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/cards/{token}/stoporders/{stop_order_token}".format(
            token=quote(str(token), safe=""),
            stop_order_token=quote(str(stop_order_token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | StopOrderResponse | None:
    if response.status_code == 200:
        response_200 = StopOrderResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | StopOrderResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    stop_order_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: StopOrderUpdateRequest | Unset = UNSET,
) -> Response[Any | StopOrderResponse]:
    """Updates a stop order by token

    Args:
        token (str):
        stop_order_token (str):
        body (StopOrderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StopOrderResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        stop_order_token=stop_order_token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    stop_order_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: StopOrderUpdateRequest | Unset = UNSET,
) -> Any | StopOrderResponse | None:
    """Updates a stop order by token

    Args:
        token (str):
        stop_order_token (str):
        body (StopOrderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StopOrderResponse
    """

    return sync_detailed(
        token=token,
        stop_order_token=stop_order_token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    stop_order_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: StopOrderUpdateRequest | Unset = UNSET,
) -> Response[Any | StopOrderResponse]:
    """Updates a stop order by token

    Args:
        token (str):
        stop_order_token (str):
        body (StopOrderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StopOrderResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        stop_order_token=stop_order_token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    stop_order_token: str,
    *,
    client: AuthenticatedClient | Client,
    body: StopOrderUpdateRequest | Unset = UNSET,
) -> Any | StopOrderResponse | None:
    """Updates a stop order by token

    Args:
        token (str):
        stop_order_token (str):
        body (StopOrderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StopOrderResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            stop_order_token=stop_order_token,
            client=client,
            body=body,
        )
    ).parsed
