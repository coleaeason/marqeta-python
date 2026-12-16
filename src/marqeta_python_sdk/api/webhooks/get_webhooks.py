from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_response_model_list_response import WebhookResponseModelListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    active: bool | Unset = False,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-createdTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["active"] = active

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WebhookResponseModelListResponse | None:
    if response.status_code == 200:
        response_200 = WebhookResponseModelListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | WebhookResponseModelListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    active: bool | Unset = False,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-createdTime",
) -> Response[Any | WebhookResponseModelListResponse]:
    """List webhooks

     Returns an array of all webhooks.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, sorting>>, and <</core-api/sorting-and-pagination, pagination>>.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        active (bool | Unset):  Default: False.
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModelListResponse]
    """

    kwargs = _get_kwargs(
        active=active,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    active: bool | Unset = False,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-createdTime",
) -> Any | WebhookResponseModelListResponse | None:
    """List webhooks

     Returns an array of all webhooks.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, sorting>>, and <</core-api/sorting-and-pagination, pagination>>.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        active (bool | Unset):  Default: False.
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModelListResponse
    """

    return sync_detailed(
        client=client,
        active=active,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    active: bool | Unset = False,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-createdTime",
) -> Response[Any | WebhookResponseModelListResponse]:
    """List webhooks

     Returns an array of all webhooks.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, sorting>>, and <</core-api/sorting-and-pagination, pagination>>.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        active (bool | Unset):  Default: False.
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseModelListResponse]
    """

    kwargs = _get_kwargs(
        active=active,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    active: bool | Unset = False,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-createdTime",
) -> Any | WebhookResponseModelListResponse | None:
    """List webhooks

     Returns an array of all webhooks.

    This endpoint supports <</core-api/field-filtering, field filtering>>, <</core-api/sorting-and-
    pagination, sorting>>, and <</core-api/sorting-and-pagination, pagination>>.

    [NOTE]
    As shown in the example, `config.secret`, `config.basic_auth_username`, and
    `config.basic_auth_password` are masked in responses to this and all other requests.
    To ensure you can access these values as needed, update them on your endpoint, store them securely,
    and then <</core-api/webhooks#put, update the webhook subscription>>.

    Args:
        active (bool | Unset):  Default: False.
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseModelListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            active=active,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
        )
    ).parsed
