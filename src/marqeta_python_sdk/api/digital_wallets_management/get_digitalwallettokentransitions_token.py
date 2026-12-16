from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.digital_wallet_token_transition_response import DigitalWalletTokenTransitionResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    fields: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["fields"] = fields

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallettokentransitions/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DigitalWalletTokenTransitionResponse | None:
    if response.status_code == 200:
        response_200 = DigitalWalletTokenTransitionResponse.from_dict(response.json())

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
) -> Response[Any | DigitalWalletTokenTransitionResponse]:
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
    fields: str | Unset = UNSET,
) -> Response[Any | DigitalWalletTokenTransitionResponse]:
    """Retrieve digital wallet token transition

     Use this endpoint to retrieve a specific digital wallet token transition.

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenTransitionResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        fields=fields,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
) -> Any | DigitalWalletTokenTransitionResponse | None:
    """Retrieve digital wallet token transition

     Use this endpoint to retrieve a specific digital wallet token transition.

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenTransitionResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        fields=fields,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
) -> Response[Any | DigitalWalletTokenTransitionResponse]:
    """Retrieve digital wallet token transition

     Use this endpoint to retrieve a specific digital wallet token transition.

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DigitalWalletTokenTransitionResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        fields=fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    fields: str | Unset = UNSET,
) -> Any | DigitalWalletTokenTransitionResponse | None:
    """Retrieve digital wallet token transition

     Use this endpoint to retrieve a specific digital wallet token transition.

    This endpoint supports <</core-api/field-filtering, field filtering>>.

    Args:
        token (str):
        fields (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DigitalWalletTokenTransitionResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            fields=fields,
        )
    ).parsed
