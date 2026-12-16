from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_message_from_web_push_provisioning_request import ErrorMessageFromWebPushProvisioningRequest
from ...models.request_for_wpp_parameters import RequestForWppParameters
from ...models.web_push_provisioning import WebPushProvisioning
from ...types import Response


def _get_kwargs(
    *,
    body: RequestForWppParameters,
    req_sys_id: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["req-sys-id"] = req_sys_id

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/digitalwallets/wpp/parameters",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning | None:
    if response.status_code == 200:
        response_200 = WebPushProvisioning.from_dict(response.json())

        return response_200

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
) -> Response[ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RequestForWppParameters,
    req_sys_id: str,
) -> Response[ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning]:
    """API to query for the web push provisioning related parameters, such as: google piaid/integrator_id,
    apple partnerId, apple Card Template Identifier

    Args:
        req_sys_id (str):
        body (RequestForWppParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning]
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
    body: RequestForWppParameters,
    req_sys_id: str,
) -> ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning | None:
    """API to query for the web push provisioning related parameters, such as: google piaid/integrator_id,
    apple partnerId, apple Card Template Identifier

    Args:
        req_sys_id (str):
        body (RequestForWppParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning
    """

    return sync_detailed(
        client=client,
        body=body,
        req_sys_id=req_sys_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RequestForWppParameters,
    req_sys_id: str,
) -> Response[ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning]:
    """API to query for the web push provisioning related parameters, such as: google piaid/integrator_id,
    apple partnerId, apple Card Template Identifier

    Args:
        req_sys_id (str):
        body (RequestForWppParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning]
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
    body: RequestForWppParameters,
    req_sys_id: str,
) -> ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning | None:
    """API to query for the web push provisioning related parameters, such as: google piaid/integrator_id,
    apple partnerId, apple Card Template Identifier

    Args:
        req_sys_id (str):
        body (RequestForWppParameters):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorMessageFromWebPushProvisioningRequest | WebPushProvisioning
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            req_sys_id=req_sys_id,
        )
    ).parsed
