from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_alias_inquiry_request import AdsAliasInquiryRequest
from ...models.ads_alias_inquiry_response import AdsAliasInquiryResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AdsAliasInquiryRequest,
    participant_id: str,
    req_sys_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["participant-id"] = participant_id

    headers["req-sys-id"] = req_sys_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/aliasdirectory/visa/aliases/inquiry",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AdsAliasInquiryResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AdsAliasInquiryResponse.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[AdsAliasInquiryResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsAliasInquiryRequest,
    participant_id: str,
    req_sys_id: str,
) -> Response[Any | list[AdsAliasInquiryResponse]]:
    """Check for Visa Alias

     Use this endpoint to check for available Visa Aliases for alias resolution.
    One or more Visa Aliases may be available.

    Args:
        participant_id (str):
        req_sys_id (str):
        body (AdsAliasInquiryRequest): Request object that checks for Visa Aliases that are
            available for alias resolution.
            One or more Visa Aliases may be available.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AdsAliasInquiryResponse]]
    """

    kwargs = _get_kwargs(
        body=body,
        participant_id=participant_id,
        req_sys_id=req_sys_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AdsAliasInquiryRequest,
    participant_id: str,
    req_sys_id: str,
) -> Any | list[AdsAliasInquiryResponse] | None:
    """Check for Visa Alias

     Use this endpoint to check for available Visa Aliases for alias resolution.
    One or more Visa Aliases may be available.

    Args:
        participant_id (str):
        req_sys_id (str):
        body (AdsAliasInquiryRequest): Request object that checks for Visa Aliases that are
            available for alias resolution.
            One or more Visa Aliases may be available.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AdsAliasInquiryResponse]
    """

    return sync_detailed(
        client=client,
        body=body,
        participant_id=participant_id,
        req_sys_id=req_sys_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsAliasInquiryRequest,
    participant_id: str,
    req_sys_id: str,
) -> Response[Any | list[AdsAliasInquiryResponse]]:
    """Check for Visa Alias

     Use this endpoint to check for available Visa Aliases for alias resolution.
    One or more Visa Aliases may be available.

    Args:
        participant_id (str):
        req_sys_id (str):
        body (AdsAliasInquiryRequest): Request object that checks for Visa Aliases that are
            available for alias resolution.
            One or more Visa Aliases may be available.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AdsAliasInquiryResponse]]
    """

    kwargs = _get_kwargs(
        body=body,
        participant_id=participant_id,
        req_sys_id=req_sys_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AdsAliasInquiryRequest,
    participant_id: str,
    req_sys_id: str,
) -> Any | list[AdsAliasInquiryResponse] | None:
    """Check for Visa Alias

     Use this endpoint to check for available Visa Aliases for alias resolution.
    One or more Visa Aliases may be available.

    Args:
        participant_id (str):
        req_sys_id (str):
        body (AdsAliasInquiryRequest): Request object that checks for Visa Aliases that are
            available for alias resolution.
            One or more Visa Aliases may be available.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AdsAliasInquiryResponse]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            participant_id=participant_id,
            req_sys_id=req_sys_id,
        )
    ).parsed
