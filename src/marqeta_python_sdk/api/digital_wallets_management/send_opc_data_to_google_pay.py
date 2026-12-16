from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_message_from_web_push_provisioning_request import ErrorMessageFromWebPushProvisioningRequest
from ...models.sending_provisioning_data_to_google_pay_backend_request import (
    SendingProvisioningDataToGooglePayBackendRequest,
)
from ...types import Response


def _get_kwargs(
    *,
    body: SendingProvisioningDataToGooglePayBackendRequest,
    req_sys_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/wpp/googlePayPushProvisioningNotification",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorMessageFromWebPushProvisioningRequest | None:
    if response.status_code == 202:
        response_202 = cast(Any, None)
        return response_202

    if response.status_code == 400:
        response_400 = ErrorMessageFromWebPushProvisioningRequest.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorMessageFromWebPushProvisioningRequest.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = ErrorMessageFromWebPushProvisioningRequest.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ErrorMessageFromWebPushProvisioningRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SendingProvisioningDataToGooglePayBackendRequest,
    req_sys_id: str,
) -> Response[Any | ErrorMessageFromWebPushProvisioningRequest]:
    """Create request for Google Wallet web push provisioning

     Use this endpoint to add a card to Google Wallet via a web application.

    This endpoint does not return a payload in response to a request.
    Instead, a successful call will return a response code only.

    Args:
        req_sys_id (str):
        body (SendingProvisioningDataToGooglePayBackendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorMessageFromWebPushProvisioningRequest]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SendingProvisioningDataToGooglePayBackendRequest,
    req_sys_id: str,
) -> Any | ErrorMessageFromWebPushProvisioningRequest | None:
    """Create request for Google Wallet web push provisioning

     Use this endpoint to add a card to Google Wallet via a web application.

    This endpoint does not return a payload in response to a request.
    Instead, a successful call will return a response code only.

    Args:
        req_sys_id (str):
        body (SendingProvisioningDataToGooglePayBackendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorMessageFromWebPushProvisioningRequest
    """

    return sync_detailed(
        client=client,
        body=body,
        req_sys_id=req_sys_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SendingProvisioningDataToGooglePayBackendRequest,
    req_sys_id: str,
) -> Response[Any | ErrorMessageFromWebPushProvisioningRequest]:
    """Create request for Google Wallet web push provisioning

     Use this endpoint to add a card to Google Wallet via a web application.

    This endpoint does not return a payload in response to a request.
    Instead, a successful call will return a response code only.

    Args:
        req_sys_id (str):
        body (SendingProvisioningDataToGooglePayBackendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorMessageFromWebPushProvisioningRequest]
    """

    kwargs = _get_kwargs(
        body=body,
        req_sys_id=req_sys_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SendingProvisioningDataToGooglePayBackendRequest,
    req_sys_id: str,
) -> Any | ErrorMessageFromWebPushProvisioningRequest | None:
    """Create request for Google Wallet web push provisioning

     Use this endpoint to add a card to Google Wallet via a web application.

    This endpoint does not return a payload in response to a request.
    Instead, a successful call will return a response code only.

    Args:
        req_sys_id (str):
        body (SendingProvisioningDataToGooglePayBackendRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorMessageFromWebPushProvisioningRequest
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            req_sys_id=req_sys_id,
        )
    ).parsed
