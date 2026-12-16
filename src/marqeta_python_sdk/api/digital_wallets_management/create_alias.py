from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_create_alias_request import AdsCreateAliasRequest
from ...models.ads_create_alias_response import AdsCreateAliasResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AdsCreateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/aliasdirectory/visa/aliases",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdsCreateAliasResponse | Any | None:
    if response.status_code == 200:
        response_200 = AdsCreateAliasResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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
) -> Response[AdsCreateAliasResponse | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsCreateAliasResponse | Any]:
    """Create a Visa Alias

     Use this endpoint to create a Visa Alias.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateAliasRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsCreateAliasResponse | Any]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> AdsCreateAliasResponse | Any | None:
    """Create a Visa Alias

     Use this endpoint to create a Visa Alias.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateAliasRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsCreateAliasResponse | Any
    """

    return sync_detailed(
        client=client,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsCreateAliasResponse | Any]:
    """Create a Visa Alias

     Use this endpoint to create a Visa Alias.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateAliasRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsCreateAliasResponse | Any]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AdsCreateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> AdsCreateAliasResponse | Any | None:
    """Create a Visa Alias

     Use this endpoint to create a Visa Alias.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsCreateAliasRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsCreateAliasResponse | Any
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
