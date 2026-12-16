from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.push_to_card_list_response import PushToCardListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 10,
    user_token: str,
    fields: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["user_token"] = user_token

    params["fields"] = fields

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/pushtocards/paymentcard",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PushToCardListResponse | None:
    if response.status_code == 200:
        response_200 = PushToCardListResponse.from_dict(response.json())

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
) -> Response[Any | PushToCardListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    user_token: str,
    fields: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Response[Any | PushToCardListResponse]:
    """Returns all push-to-card payment card details

    Args:
        count (int | Unset):  Default: 10.
        user_token (str):
        fields (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PushToCardListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        user_token=user_token,
        fields=fields,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    user_token: str,
    fields: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Any | PushToCardListResponse | None:
    """Returns all push-to-card payment card details

    Args:
        count (int | Unset):  Default: 10.
        user_token (str):
        fields (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PushToCardListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        user_token=user_token,
        fields=fields,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    user_token: str,
    fields: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Response[Any | PushToCardListResponse]:
    """Returns all push-to-card payment card details

    Args:
        count (int | Unset):  Default: 10.
        user_token (str):
        fields (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PushToCardListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        user_token=user_token,
        fields=fields,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    user_token: str,
    fields: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
) -> Any | PushToCardListResponse | None:
    """Returns all push-to-card payment card details

    Args:
        count (int | Unset):  Default: 10.
        user_token (str):
        fields (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PushToCardListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            user_token=user_token,
            fields=fields,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
