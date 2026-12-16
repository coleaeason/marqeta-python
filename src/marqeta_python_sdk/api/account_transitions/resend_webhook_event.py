from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.resend_webhook_event_event_type import ResendWebhookEventEventType
from ...models.webhook_event_resend_container_response import WebhookEventResendContainerResponse
from ...types import Response


def _get_kwargs(
    event_type: ResendWebhookEventEventType,
    resource_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/{event_type}/{resource_token}".format(
            event_type=quote(str(event_type), safe=""),
            resource_token=quote(str(resource_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | WebhookEventResendContainerResponse:
    if response.status_code == 200:
        response_200 = WebhookEventResendContainerResponse.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | WebhookEventResendContainerResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    event_type: ResendWebhookEventEventType,
    resource_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | WebhookEventResendContainerResponse]:
    """Resend credit event notification

     Resends a credit event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is
    empty.
    The event notification is resent to your webhook endpoint and also returned in the response to this
    request.

    For details on how to configure your webhook endpoint, see the About Webhooks <</developer-
    guides/about-webhooks#_tutorial, tutorial>>.
    For the complete `/webhooks` endpoint reference, see <</core-api/webhooks, Webhooks>>.

    Args:
        event_type (ResendWebhookEventEventType):
        resource_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEventResendContainerResponse]
    """

    kwargs = _get_kwargs(
        event_type=event_type,
        resource_token=resource_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    event_type: ResendWebhookEventEventType,
    resource_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | WebhookEventResendContainerResponse | None:
    """Resend credit event notification

     Resends a credit event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is
    empty.
    The event notification is resent to your webhook endpoint and also returned in the response to this
    request.

    For details on how to configure your webhook endpoint, see the About Webhooks <</developer-
    guides/about-webhooks#_tutorial, tutorial>>.
    For the complete `/webhooks` endpoint reference, see <</core-api/webhooks, Webhooks>>.

    Args:
        event_type (ResendWebhookEventEventType):
        resource_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEventResendContainerResponse
    """

    return sync_detailed(
        event_type=event_type,
        resource_token=resource_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    event_type: ResendWebhookEventEventType,
    resource_token: str,
    *,
    client: AuthenticatedClient,
) -> Response[Error | WebhookEventResendContainerResponse]:
    """Resend credit event notification

     Resends a credit event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is
    empty.
    The event notification is resent to your webhook endpoint and also returned in the response to this
    request.

    For details on how to configure your webhook endpoint, see the About Webhooks <</developer-
    guides/about-webhooks#_tutorial, tutorial>>.
    For the complete `/webhooks` endpoint reference, see <</core-api/webhooks, Webhooks>>.

    Args:
        event_type (ResendWebhookEventEventType):
        resource_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WebhookEventResendContainerResponse]
    """

    kwargs = _get_kwargs(
        event_type=event_type,
        resource_token=resource_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    event_type: ResendWebhookEventEventType,
    resource_token: str,
    *,
    client: AuthenticatedClient,
) -> Error | WebhookEventResendContainerResponse | None:
    """Resend credit event notification

     Resends a credit event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is
    empty.
    The event notification is resent to your webhook endpoint and also returned in the response to this
    request.

    For details on how to configure your webhook endpoint, see the About Webhooks <</developer-
    guides/about-webhooks#_tutorial, tutorial>>.
    For the complete `/webhooks` endpoint reference, see <</core-api/webhooks, Webhooks>>.

    Args:
        event_type (ResendWebhookEventEventType):
        resource_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WebhookEventResendContainerResponse
    """

    return (
        await asyncio_detailed(
            event_type=event_type,
            resource_token=resource_token,
            client=client,
        )
    ).parsed
