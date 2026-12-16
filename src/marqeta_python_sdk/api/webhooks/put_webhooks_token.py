from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_base_model import WebhookBaseModel
from ...models.webhook_response_model import WebhookResponseModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    body: WebhookBaseModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/webhooks/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WebhookResponseModel | None:
    if response.status_code == 200:
        response_200 = WebhookResponseModel.from_dict(response.json())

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
) -> Response[Any | WebhookResponseModel]:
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
    body: WebhookBaseModel | Unset = UNSET,
) -> Response[Any | WebhookResponseModel]:
    """Update webhook

     Updates a webhook.

    You can also use this endpoint to disable webhooks you no longer want to receive—there is no
    `DELETE` method available to remove unneeded webhooks.
    To disable a webhook, use this endpoint to set its `active` field to `false`.
    After you disable a webhook, the Marqeta platform stops delivering event notifications to its
    endpoint.
    This applies both to new events and to any retries that were pending when you disabled the webhook;
    pending retries are not delivered.
    To resume delivery, set `active` back to `true`; only events that occur after re-activation are
    delivered.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.
    When modifying authentication credentials, update the endpoint configuration before updating your
    webhook subscription to avoid missing any important event notifications.

    For instructions on managing your webhooks via the Developer Dashboard, see the <</developer-
    guides/developer-tools/#_to_disable_a_webhook, Developer Tools>> guide.

    Args:
        token (str):
        body (WebhookBaseModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModel]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookBaseModel | Unset = UNSET,
) -> Any | WebhookResponseModel | None:
    """Update webhook

     Updates a webhook.

    You can also use this endpoint to disable webhooks you no longer want to receive—there is no
    `DELETE` method available to remove unneeded webhooks.
    To disable a webhook, use this endpoint to set its `active` field to `false`.
    After you disable a webhook, the Marqeta platform stops delivering event notifications to its
    endpoint.
    This applies both to new events and to any retries that were pending when you disabled the webhook;
    pending retries are not delivered.
    To resume delivery, set `active` back to `true`; only events that occur after re-activation are
    delivered.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.
    When modifying authentication credentials, update the endpoint configuration before updating your
    webhook subscription to avoid missing any important event notifications.

    For instructions on managing your webhooks via the Developer Dashboard, see the <</developer-
    guides/developer-tools/#_to_disable_a_webhook, Developer Tools>> guide.

    Args:
        token (str):
        body (WebhookBaseModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModel
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookBaseModel | Unset = UNSET,
) -> Response[Any | WebhookResponseModel]:
    """Update webhook

     Updates a webhook.

    You can also use this endpoint to disable webhooks you no longer want to receive—there is no
    `DELETE` method available to remove unneeded webhooks.
    To disable a webhook, use this endpoint to set its `active` field to `false`.
    After you disable a webhook, the Marqeta platform stops delivering event notifications to its
    endpoint.
    This applies both to new events and to any retries that were pending when you disabled the webhook;
    pending retries are not delivered.
    To resume delivery, set `active` back to `true`; only events that occur after re-activation are
    delivered.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.
    When modifying authentication credentials, update the endpoint configuration before updating your
    webhook subscription to avoid missing any important event notifications.

    For instructions on managing your webhooks via the Developer Dashboard, see the <</developer-
    guides/developer-tools/#_to_disable_a_webhook, Developer Tools>> guide.

    Args:
        token (str):
        body (WebhookBaseModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModel]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: WebhookBaseModel | Unset = UNSET,
) -> Any | WebhookResponseModel | None:
    """Update webhook

     Updates a webhook.

    You can also use this endpoint to disable webhooks you no longer want to receive—there is no
    `DELETE` method available to remove unneeded webhooks.
    To disable a webhook, use this endpoint to set its `active` field to `false`.
    After you disable a webhook, the Marqeta platform stops delivering event notifications to its
    endpoint.
    This applies both to new events and to any retries that were pending when you disabled the webhook;
    pending retries are not delivered.
    To resume delivery, set `active` back to `true`; only events that occur after re-activation are
    delivered.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.
    When modifying authentication credentials, update the endpoint configuration before updating your
    webhook subscription to avoid missing any important event notifications.

    For instructions on managing your webhooks via the Developer Dashboard, see the <</developer-
    guides/developer-tools/#_to_disable_a_webhook, Developer Tools>> guide.

    Args:
        token (str):
        body (WebhookBaseModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModel
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
