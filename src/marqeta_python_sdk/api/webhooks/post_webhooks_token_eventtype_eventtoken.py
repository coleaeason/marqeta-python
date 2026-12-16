from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_webhooks_token_eventtype_eventtoken_event_type import PostWebhooksTokenEventtypeEventtokenEventType
from ...types import Response


def _get_kwargs(
    token: str,
    event_type: PostWebhooksTokenEventtypeEventtokenEventType,
    event_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/{token}/{event_type}/{event_token}".format(
            token=quote(str(token), safe=""),
            event_type=quote(str(event_type), safe=""),
            event_token=quote(str(event_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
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
    token: str,
    event_type: PostWebhooksTokenEventtypeEventtokenEventType,
    event_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any]:
    """Resend event notification

     Resends an event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is
    empty.
    The event notification is resent to your webhook endpoint and is also returned in the response to
    this request.

    Args:
        token (str):
        event_type (PostWebhooksTokenEventtypeEventtokenEventType):
        event_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        token=token,
        event_type=event_type,
        event_token=event_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    token: str,
    event_type: PostWebhooksTokenEventtypeEventtokenEventType,
    event_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any]:
    """Resend event notification

     Resends an event notification to your webhook endpoint.

    Although you send this request as a `POST`, all parameters are passed in the URL and the body is
    empty.
    The event notification is resent to your webhook endpoint and is also returned in the response to
    this request.

    Args:
        token (str):
        event_type (PostWebhooksTokenEventtypeEventtokenEventType):
        event_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        token=token,
        event_type=event_type,
        event_token=event_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
