from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ads_card_response import AdsCardResponse
from ...types import Response


def _get_kwargs(
    payment_credential_id: str,
    *,
    req_sys_id: str,
    participant_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    headers["participant-id"] = participant_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/digitalwallets/aliasdirectory/visa/cards/{payment_credential_id}".format(
            payment_credential_id=quote(str(payment_credential_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AdsCardResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemasads_cards_response_item_data in _response_200:
            componentsschemasads_cards_response_item = AdsCardResponse.from_dict(
                componentsschemasads_cards_response_item_data
            )

            response_200.append(componentsschemasads_cards_response_item)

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
) -> Response[Any | list[AdsCardResponse]]:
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
    req_sys_id: str,
    participant_id: str,
) -> Response[Any | list[AdsCardResponse]]:
    """Retrieve payment credential

     Use this endpoint to retrieve an existing payment credential.

    Args:
        payment_credential_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AdsCardResponse]]
    """

    kwargs = _get_kwargs(
        payment_credential_id=payment_credential_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    payment_credential_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Any | list[AdsCardResponse] | None:
    """Retrieve payment credential

     Use this endpoint to retrieve an existing payment credential.

    Args:
        payment_credential_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AdsCardResponse]
    """

    return sync_detailed(
        payment_credential_id=payment_credential_id,
        client=client,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    ).parsed


async def asyncio_detailed(
    payment_credential_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Response[Any | list[AdsCardResponse]]:
    """Retrieve payment credential

     Use this endpoint to retrieve an existing payment credential.

    Args:
        payment_credential_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AdsCardResponse]]
    """

    kwargs = _get_kwargs(
        payment_credential_id=payment_credential_id,
        req_sys_id=req_sys_id,
        participant_id=participant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    payment_credential_id: str,
    *,
    client: AuthenticatedClient | Client,
    req_sys_id: str,
    participant_id: str,
) -> Any | list[AdsCardResponse] | None:
    """Retrieve payment credential

     Use this endpoint to retrieve an existing payment credential.

    Args:
        payment_credential_id (str):
        req_sys_id (str):
        participant_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AdsCardResponse]
    """

    return (
        await asyncio_detailed(
            payment_credential_id=payment_credential_id,
            client=client,
            req_sys_id=req_sys_id,
            participant_id=participant_id,
        )
    ).parsed
