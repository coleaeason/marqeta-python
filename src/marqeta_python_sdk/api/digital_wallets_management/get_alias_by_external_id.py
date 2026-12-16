from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_get_by_external_id_request import AdsGetByExternalIdRequest
from ...models.ads_get_by_external_id_response import AdsGetByExternalIdResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AdsGetByExternalIdRequest,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/aliasdirectory/visa/aliases/getByExternalId",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdsGetByExternalIdResponse | Any | None:
    if response.status_code == 200:
        response_200 = AdsGetByExternalIdResponse.from_dict(response.json())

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
) -> Response[AdsGetByExternalIdResponse | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdsGetByExternalIdRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsGetByExternalIdResponse | Any]:
    """Retrieve Visa Alias by external ID

     Use this endpoint to retrieve a Visa Alias by its external ID.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsGetByExternalIdRequest): Request to get a Visa Alias by external ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsGetByExternalIdResponse | Any]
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
    body: AdsGetByExternalIdRequest,
    req_sys_id: str,
    participant_id: str,
) -> AdsGetByExternalIdResponse | Any | None:
    """Retrieve Visa Alias by external ID

     Use this endpoint to retrieve a Visa Alias by its external ID.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsGetByExternalIdRequest): Request to get a Visa Alias by external ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsGetByExternalIdResponse | Any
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
    body: AdsGetByExternalIdRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsGetByExternalIdResponse | Any]:
    """Retrieve Visa Alias by external ID

     Use this endpoint to retrieve a Visa Alias by its external ID.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsGetByExternalIdRequest): Request to get a Visa Alias by external ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsGetByExternalIdResponse | Any]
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
    body: AdsGetByExternalIdRequest,
    req_sys_id: str,
    participant_id: str,
) -> AdsGetByExternalIdResponse | Any | None:
    """Retrieve Visa Alias by external ID

     Use this endpoint to retrieve a Visa Alias by its external ID.

    Args:
        req_sys_id (str):
        participant_id (str):
        body (AdsGetByExternalIdRequest): Request to get a Visa Alias by external ID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsGetByExternalIdResponse | Any
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
