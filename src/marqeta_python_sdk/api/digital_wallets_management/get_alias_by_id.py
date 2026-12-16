from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_alias_response import AdsAliasResponse
from ...types import Response


def _get_kwargs(
    alias_id: str,
    *,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/aliasdirectory/visa/aliases/{alias_id}".format(
            alias_id=quote(str(alias_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AdsAliasResponse | Any | None:
    if response.status_code == 200:
        response_200 = AdsAliasResponse.from_dict(response.json())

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
) -> Response[AdsAliasResponse | Any]:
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
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsAliasResponse | Any]:
    """Retrieve Visa Alias by Visa Alias ID

     Use this endpoint to retrieve a Visa Alias by its Visa Alias ID.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsAliasResponse | Any]
    """

    kwargs = _get_kwargs(
        alias_id=alias_id,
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
    req_sys_id: str,
    participant_id: str,
) -> AdsAliasResponse | Any | None:
    """Retrieve Visa Alias by Visa Alias ID

     Use this endpoint to retrieve a Visa Alias by its Visa Alias ID.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsAliasResponse | Any
    """

    return sync_detailed(
        alias_id=alias_id,
        client=client,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Response[AdsAliasResponse | Any]:
    """Retrieve Visa Alias by Visa Alias ID

     Use this endpoint to retrieve a Visa Alias by its Visa Alias ID.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdsAliasResponse | Any]
    """

    kwargs = _get_kwargs(
        alias_id=alias_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alias_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> AdsAliasResponse | Any | None:
    """Retrieve Visa Alias by Visa Alias ID

     Use this endpoint to retrieve a Visa Alias by its Visa Alias ID.

    Args:
        alias_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdsAliasResponse | Any
    """

    return (
        await asyncio_detailed(
            alias_id=alias_id,
            client=client,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
