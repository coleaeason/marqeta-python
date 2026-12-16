from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.client_access_token_request import ClientAccessTokenRequest
from ...models.client_access_token_response import ClientAccessTokenResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ClientAccessTokenRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/users/auth/clientaccesstoken",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ClientAccessTokenResponse | None:
    if response.status_code == 201:
        response_201 = ClientAccessTokenResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ClientAccessTokenResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClientAccessTokenRequest | Unset = UNSET,
) -> Response[Any | ClientAccessTokenResponse]:
    """Create client access token

     Each time you want to display a virtual card's sensitive data (for example, when using
    `marqeta.js`), you must first request a new, single-use client access token from the Marqeta
    platform by sending a `POST` request to the `/users/auth/clientaccesstoken` endpoint.
    Unredeemed client access tokens expire after five minutes.

    Args:
        body (ClientAccessTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClientAccessTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ClientAccessTokenRequest | Unset = UNSET,
) -> Any | ClientAccessTokenResponse | None:
    """Create client access token

     Each time you want to display a virtual card's sensitive data (for example, when using
    `marqeta.js`), you must first request a new, single-use client access token from the Marqeta
    platform by sending a `POST` request to the `/users/auth/clientaccesstoken` endpoint.
    Unredeemed client access tokens expire after five minutes.

    Args:
        body (ClientAccessTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClientAccessTokenResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClientAccessTokenRequest | Unset = UNSET,
) -> Response[Any | ClientAccessTokenResponse]:
    """Create client access token

     Each time you want to display a virtual card's sensitive data (for example, when using
    `marqeta.js`), you must first request a new, single-use client access token from the Marqeta
    platform by sending a `POST` request to the `/users/auth/clientaccesstoken` endpoint.
    Unredeemed client access tokens expire after five minutes.

    Args:
        body (ClientAccessTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ClientAccessTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ClientAccessTokenRequest | Unset = UNSET,
) -> Any | ClientAccessTokenResponse | None:
    """Create client access token

     Each time you want to display a virtual card's sensitive data (for example, when using
    `marqeta.js`), you must first request a new, single-use client access token from the Marqeta
    platform by sending a `POST` request to the `/users/auth/clientaccesstoken` endpoint.
    Unredeemed client access tokens expire after five minutes.

    Args:
        body (ClientAccessTokenRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ClientAccessTokenResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
