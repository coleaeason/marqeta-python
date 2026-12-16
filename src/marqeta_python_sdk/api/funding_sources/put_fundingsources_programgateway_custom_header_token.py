from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gateway_program_custom_header_update_request import GatewayProgramCustomHeaderUpdateRequest
from ...models.gateway_program_funding_source_response import GatewayProgramFundingSourceResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    body: GatewayProgramCustomHeaderUpdateRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/fundingsources/programgateway/customheaders/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GatewayProgramFundingSourceResponse | None:
    if response.status_code == 200:
        response_200 = GatewayProgramFundingSourceResponse.from_dict(response.json())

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
) -> Response[Any | GatewayProgramFundingSourceResponse]:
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
    body: GatewayProgramCustomHeaderUpdateRequest | Unset = UNSET,
) -> Response[Any | GatewayProgramFundingSourceResponse]:
    """Updates a specific gateway program funding source Custom headers

    Args:
        token (str):
        body (GatewayProgramCustomHeaderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GatewayProgramFundingSourceResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayProgramCustomHeaderUpdateRequest | Unset = UNSET,
) -> Any | GatewayProgramFundingSourceResponse | None:
    """Updates a specific gateway program funding source Custom headers

    Args:
        token (str):
        body (GatewayProgramCustomHeaderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GatewayProgramFundingSourceResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayProgramCustomHeaderUpdateRequest | Unset = UNSET,
) -> Response[Any | GatewayProgramFundingSourceResponse]:
    """Updates a specific gateway program funding source Custom headers

    Args:
        token (str):
        body (GatewayProgramCustomHeaderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GatewayProgramFundingSourceResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: GatewayProgramCustomHeaderUpdateRequest | Unset = UNSET,
) -> Any | GatewayProgramFundingSourceResponse | None:
    """Updates a specific gateway program funding source Custom headers

    Args:
        token (str):
        body (GatewayProgramCustomHeaderUpdateRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GatewayProgramFundingSourceResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
