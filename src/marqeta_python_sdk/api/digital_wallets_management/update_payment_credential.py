from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_card_details_request import AdsCardDetailsRequest
from ...types import Response


def _get_kwargs(
    payment_credential_id: str,
    *,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/digitalwallets/aliasdirectory/visa/cards/{payment_credential_id}".format(
            payment_credential_id=quote(str(payment_credential_id), safe=""),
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

    if response.status_code == 422:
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
    payment_credential_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any]:
    """Update payment credential

     Use this endpoint to update an existing payment credential.

    Args:
        payment_credential_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsCardDetailsRequest): Request object for creating or updating a Visa ADS card.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        payment_credential_id=payment_credential_id,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    payment_credential_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdsCardDetailsRequest,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any]:
    """Update payment credential

     Use this endpoint to update an existing payment credential.

    Args:
        payment_credential_id (str):
        req_sys_id (str):
        participant_id (str):
        body (AdsCardDetailsRequest): Request object for creating or updating a Visa ADS card.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        payment_credential_id=payment_credential_id,
        body=body,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
