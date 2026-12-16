from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_response_model import WebhookResponseModel
from ...types import Response


def _get_kwargs(
    token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WebhookResponseModel | None:
    if response.status_code == 200:
        response_200 = WebhookResponseModel.from_dict(response.json())

        return response_200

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
) -> Response[Any | WebhookResponseModel]:
    """Retrieve webhook

     Retrieves a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModel]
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
) -> Any | WebhookResponseModel | None:
    """Retrieve webhook

     Retrieves a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModel
    """

    return sync_detailed(
        token=token,
        client=client,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | WebhookResponseModel]:
    """Retrieve webhook

     Retrieves a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModel]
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
) -> Any | WebhookResponseModel | None:
    """Retrieve webhook

     Retrieves a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        token (str):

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
        )
    ).parsed
