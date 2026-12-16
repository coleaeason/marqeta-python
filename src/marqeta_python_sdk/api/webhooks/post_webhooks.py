from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_request_model import WebhookRequestModel
from ...models.webhook_response_model import WebhookResponseModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: WebhookRequestModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WebhookResponseModel | None:
    if response.status_code == 201:
        response_201 = WebhookResponseModel.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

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
    *,
    client: AuthenticatedClient | Client,
    body: WebhookRequestModel | Unset = UNSET,
) -> Response[Any | WebhookResponseModel]:
    """Create webhook

     Creates a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.

    Args:
        body (WebhookRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookRequestModel | Unset = UNSET,
) -> Any | WebhookResponseModel | None:
    """Create webhook

     Creates a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.

    Args:
        body (WebhookRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModel
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookRequestModel | Unset = UNSET,
) -> Response[Any | WebhookResponseModel]:
    """Create webhook

     Creates a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.

    Args:
        body (WebhookRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: WebhookRequestModel | Unset = UNSET,
) -> Any | WebhookResponseModel | None:
    """Create webhook

     Creates a webhook.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To access these values later, store them securely before making the request.

    Args:
        body (WebhookRequestModel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
