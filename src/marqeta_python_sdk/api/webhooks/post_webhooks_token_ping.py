from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_ping_model import WebhookPingModel
from ...types import Response


def _get_kwargs(
    token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/{token}/ping".format(
            token=quote(str(token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | WebhookPingModel | None:
    if response.status_code == 200:
        response_200 = WebhookPingModel.from_dict(response.json())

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
) -> Response[Any | WebhookPingModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | WebhookPingModel]:
    r"""Ping webhook

     Pings your webhook endpoint.

    Send a ping request to your webhook endpoint to validate credentials and connectivity.
    Your webhook endpoint must be configured to respond.

    === Configuring your webhook endpoint

    When the Marqeta platform receives the ping request, it sends a `POST` request containing the
    following body to the URL of your webhook endpoint:

    [#ping-webhook-sample]
    [source,json]
    ----
    {
      \"pings\": [
        {
          \"token\": \"marqeta\",
          \"payload\": \"healthcheck\"
        }
      ]
    }
    ----

    To indicate that it is functioning properly, your webhook endpoint must respond with a status code
    of `200` (see <</developer-guides/signature-verification, Signature Verification>> for a code
    example that identifies a ping request).
    The response can optionally include a link:http://www.json.org/[JSON, window=\"_blank\"]-formatted
    body, for example:

    [#ping-webhook-sample-2]
    [source,json]
    ----
    {\"my_endpoint_status\": \"alive\"}
    ----

    The Marqeta platform then responds to its requestor by echoing, as-is, the response code and body
    received from your webhook endpoint.

    === Using the ping facility

    To ping a webhook endpoint, send a `POST` request to `/webhooks/{token}/ping` and use the `token`
    path parameter to specify which webhook you want to reach.
    Include an empty, link:http://www.json.org/[JSON, window=\"_blank\"]-formatted body in the request,
    that is:

    [#ping-webhook-sample-3]
    [source,json]
    ----
    {}
    ----

    The following chain of actions occurs during the successful execution of a ping operation:

    . The Marqeta platform receives the ping request (`POST` to `/webhooks/{token}/ping`).
    . The Marqeta platform sends a request to your webhook endpoint.
    . Your webhook endpoint responds with a status code of \"200\" and an optional body.
    . The Marqeta platform responds to its requestor by echoing, as-is, the response code and body it
    received from your webhook endpoint.

    [NOTE]
    If the customer-hosted endpoint fails to respond within five seconds, the Marqeta platform times out
    the request and responds with the following message body (where `<optional message>` represents
    additional details you can choose to include in the response):

    [#ping-webhook-sample-4]
    [source,json]
    ----
    {
      \"error_message\": \"Webhook operation failed \" + <optional message>,
      \"error_code\": \"422600\"
    }
    ----

    Failed pings are not automatically retried.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookPingModel]
    """

    kwargs = _get_kwargs(
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | WebhookPingModel | None:
    r"""Ping webhook

     Pings your webhook endpoint.

    Send a ping request to your webhook endpoint to validate credentials and connectivity.
    Your webhook endpoint must be configured to respond.

    === Configuring your webhook endpoint

    When the Marqeta platform receives the ping request, it sends a `POST` request containing the
    following body to the URL of your webhook endpoint:

    [#ping-webhook-sample]
    [source,json]
    ----
    {
      \"pings\": [
        {
          \"token\": \"marqeta\",
          \"payload\": \"healthcheck\"
        }
      ]
    }
    ----

    To indicate that it is functioning properly, your webhook endpoint must respond with a status code
    of `200` (see <</developer-guides/signature-verification, Signature Verification>> for a code
    example that identifies a ping request).
    The response can optionally include a link:http://www.json.org/[JSON, window=\"_blank\"]-formatted
    body, for example:

    [#ping-webhook-sample-2]
    [source,json]
    ----
    {\"my_endpoint_status\": \"alive\"}
    ----

    The Marqeta platform then responds to its requestor by echoing, as-is, the response code and body
    received from your webhook endpoint.

    === Using the ping facility

    To ping a webhook endpoint, send a `POST` request to `/webhooks/{token}/ping` and use the `token`
    path parameter to specify which webhook you want to reach.
    Include an empty, link:http://www.json.org/[JSON, window=\"_blank\"]-formatted body in the request,
    that is:

    [#ping-webhook-sample-3]
    [source,json]
    ----
    {}
    ----

    The following chain of actions occurs during the successful execution of a ping operation:

    . The Marqeta platform receives the ping request (`POST` to `/webhooks/{token}/ping`).
    . The Marqeta platform sends a request to your webhook endpoint.
    . Your webhook endpoint responds with a status code of \"200\" and an optional body.
    . The Marqeta platform responds to its requestor by echoing, as-is, the response code and body it
    received from your webhook endpoint.

    [NOTE]
    If the customer-hosted endpoint fails to respond within five seconds, the Marqeta platform times out
    the request and responds with the following message body (where `<optional message>` represents
    additional details you can choose to include in the response):

    [#ping-webhook-sample-4]
    [source,json]
    ----
    {
      \"error_message\": \"Webhook operation failed \" + <optional message>,
      \"error_code\": \"422600\"
    }
    ----

    Failed pings are not automatically retried.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookPingModel
    """

    return sync_detailed(
        token=token,
        client=client,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | WebhookPingModel]:
    r"""Ping webhook

     Pings your webhook endpoint.

    Send a ping request to your webhook endpoint to validate credentials and connectivity.
    Your webhook endpoint must be configured to respond.

    === Configuring your webhook endpoint

    When the Marqeta platform receives the ping request, it sends a `POST` request containing the
    following body to the URL of your webhook endpoint:

    [#ping-webhook-sample]
    [source,json]
    ----
    {
      \"pings\": [
        {
          \"token\": \"marqeta\",
          \"payload\": \"healthcheck\"
        }
      ]
    }
    ----

    To indicate that it is functioning properly, your webhook endpoint must respond with a status code
    of `200` (see <</developer-guides/signature-verification, Signature Verification>> for a code
    example that identifies a ping request).
    The response can optionally include a link:http://www.json.org/[JSON, window=\"_blank\"]-formatted
    body, for example:

    [#ping-webhook-sample-2]
    [source,json]
    ----
    {\"my_endpoint_status\": \"alive\"}
    ----

    The Marqeta platform then responds to its requestor by echoing, as-is, the response code and body
    received from your webhook endpoint.

    === Using the ping facility

    To ping a webhook endpoint, send a `POST` request to `/webhooks/{token}/ping` and use the `token`
    path parameter to specify which webhook you want to reach.
    Include an empty, link:http://www.json.org/[JSON, window=\"_blank\"]-formatted body in the request,
    that is:

    [#ping-webhook-sample-3]
    [source,json]
    ----
    {}
    ----

    The following chain of actions occurs during the successful execution of a ping operation:

    . The Marqeta platform receives the ping request (`POST` to `/webhooks/{token}/ping`).
    . The Marqeta platform sends a request to your webhook endpoint.
    . Your webhook endpoint responds with a status code of \"200\" and an optional body.
    . The Marqeta platform responds to its requestor by echoing, as-is, the response code and body it
    received from your webhook endpoint.

    [NOTE]
    If the customer-hosted endpoint fails to respond within five seconds, the Marqeta platform times out
    the request and responds with the following message body (where `<optional message>` represents
    additional details you can choose to include in the response):

    [#ping-webhook-sample-4]
    [source,json]
    ----
    {
      \"error_message\": \"Webhook operation failed \" + <optional message>,
      \"error_code\": \"422600\"
    }
    ----

    Failed pings are not automatically retried.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookPingModel]
    """

    kwargs = _get_kwargs(
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | WebhookPingModel | None:
    r"""Ping webhook

     Pings your webhook endpoint.

    Send a ping request to your webhook endpoint to validate credentials and connectivity.
    Your webhook endpoint must be configured to respond.

    === Configuring your webhook endpoint

    When the Marqeta platform receives the ping request, it sends a `POST` request containing the
    following body to the URL of your webhook endpoint:

    [#ping-webhook-sample]
    [source,json]
    ----
    {
      \"pings\": [
        {
          \"token\": \"marqeta\",
          \"payload\": \"healthcheck\"
        }
      ]
    }
    ----

    To indicate that it is functioning properly, your webhook endpoint must respond with a status code
    of `200` (see <</developer-guides/signature-verification, Signature Verification>> for a code
    example that identifies a ping request).
    The response can optionally include a link:http://www.json.org/[JSON, window=\"_blank\"]-formatted
    body, for example:

    [#ping-webhook-sample-2]
    [source,json]
    ----
    {\"my_endpoint_status\": \"alive\"}
    ----

    The Marqeta platform then responds to its requestor by echoing, as-is, the response code and body
    received from your webhook endpoint.

    === Using the ping facility

    To ping a webhook endpoint, send a `POST` request to `/webhooks/{token}/ping` and use the `token`
    path parameter to specify which webhook you want to reach.
    Include an empty, link:http://www.json.org/[JSON, window=\"_blank\"]-formatted body in the request,
    that is:

    [#ping-webhook-sample-3]
    [source,json]
    ----
    {}
    ----

    The following chain of actions occurs during the successful execution of a ping operation:

    . The Marqeta platform receives the ping request (`POST` to `/webhooks/{token}/ping`).
    . The Marqeta platform sends a request to your webhook endpoint.
    . Your webhook endpoint responds with a status code of \"200\" and an optional body.
    . The Marqeta platform responds to its requestor by echoing, as-is, the response code and body it
    received from your webhook endpoint.

    [NOTE]
    If the customer-hosted endpoint fails to respond within five seconds, the Marqeta platform times out
    the request and responds with the following message body (where `<optional message>` represents
    additional details you can choose to include in the response):

    [#ping-webhook-sample-4]
    [source,json]
    ----
    {
      \"error_message\": \"Webhook operation failed \" + <optional message>,
      \"error_code\": \"422600\"
    }
    ----

    Failed pings are not automatically retried.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookPingModel
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
        )
    ).parsed
