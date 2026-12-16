from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_update_alias_request import AdsUpdateAliasRequest
from ...types import Response


def _get_kwargs(
    alias_id: str,
    *,
    body: AdsUpdateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/digitalwallets/aliasdirectory/visa/aliases/{alias_id}".format(
            alias_id=quote(str(alias_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 404:
        return None

    if response.status_code == 500:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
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
    body: AdsUpdateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any]:
    """Update Visa Alias by Visa Alias ID

     Use this endpoint to update a Visa Alias by its Visa Alias ID.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsUpdateAliasRequest): Ads update alias request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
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


async def asyncio_detailed(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsUpdateAliasRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any]:
    """Update Visa Alias by Visa Alias ID

     Use this endpoint to update a Visa Alias by its Visa Alias ID.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsUpdateAliasRequest): Ads update alias request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        alias_id=alias_id,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
