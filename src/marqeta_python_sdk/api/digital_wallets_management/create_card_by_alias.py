from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_card_details_request import AdsCardDetailsRequest
from ...models.ads_create_card_details_response import AdsCreateCardDetailsResponse
from ...types import Response


def _get_kwargs(
    alias_id: str,
    *,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/aliasdirectory/visa/aliases/{alias_id}/cards".format(
            alias_id=quote(str(alias_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdsCreateCardDetailsResponse | Any | None:
    if response.status_code == 200:
        response_200 = AdsCreateCardDetailsResponse.from_dict(response.json())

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
) -> Response[AdsCreateCardDetailsResponse | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsCreateCardDetailsResponse | Any]:
    """Create Visa Alias payment credential

     Use this endpoint to create a payment credential associated with a Visa Alias.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsCardDetailsRequest): Request object for creating or updating a Visa ADS card.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsCreateCardDetailsResponse | Any]
    """

    kwargs = _get_kwargs(
        alias_id=alias_id,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> AdsCreateCardDetailsResponse | Any | None:
    """Create Visa Alias payment credential

     Use this endpoint to create a payment credential associated with a Visa Alias.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsCardDetailsRequest): Request object for creating or updating a Visa ADS card.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsCreateCardDetailsResponse | Any
    """

    return sync_detailed(
        alias_id=alias_id,
        client=client,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsCreateCardDetailsResponse | Any]:
    """Create Visa Alias payment credential

     Use this endpoint to create a payment credential associated with a Visa Alias.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsCardDetailsRequest): Request object for creating or updating a Visa ADS card.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsCreateCardDetailsResponse | Any]
    """

    kwargs = _get_kwargs(
        alias_id=alias_id,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> AdsCreateCardDetailsResponse | Any | None:
    """Create Visa Alias payment credential

     Use this endpoint to create a payment credential associated with a Visa Alias.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsCardDetailsRequest): Request object for creating or updating a Visa ADS card.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsCreateCardDetailsResponse | Any
    """

    return (
        await asyncio_detailed(
            alias_id=alias_id,
            client=client,
            body=body,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
