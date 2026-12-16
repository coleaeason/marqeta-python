from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gpa_unload_list_response import GPAUnloadListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    original_order_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["fields"] = fields

    params["sort_by"] = sort_by

    params["user_token"] = user_token

    params["business_token"] = business_token

    params["original_order_token"] = original_order_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/gpaorders/unloads",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GPAUnloadListResponse | None:
    if response.status_code == 200:
        response_200 = GPAUnloadListResponse.from_dict(response.json())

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
) -> Response[Any | GPAUnloadListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    original_order_token: str | Unset = UNSET,
) -> Response[Any | GPAUnloadListResponse]:
    """Lists all GPA returns

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        user_token (str | Unset):
        business_token (str | Unset):
        original_order_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GPAUnloadListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        user_token=user_token,
        business_token=business_token,
        original_order_token=original_order_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    original_order_token: str | Unset = UNSET,
) -> Any | GPAUnloadListResponse | None:
    """Lists all GPA returns

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        user_token (str | Unset):
        business_token (str | Unset):
        original_order_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GPAUnloadListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        user_token=user_token,
        business_token=business_token,
        original_order_token=original_order_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    original_order_token: str | Unset = UNSET,
) -> Response[Any | GPAUnloadListResponse]:
    """Lists all GPA returns

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        user_token (str | Unset):
        business_token (str | Unset):
        original_order_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GPAUnloadListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        fields=fields,
        sort_by=sort_by,
        user_token=user_token,
        business_token=business_token,
        original_order_token=original_order_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    fields: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    original_order_token: str | Unset = UNSET,
) -> Any | GPAUnloadListResponse | None:
    """Lists all GPA returns

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        fields (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        user_token (str | Unset):
        business_token (str | Unset):
        original_order_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GPAUnloadListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            fields=fields,
            sort_by=sort_by,
            user_token=user_token,
            business_token=business_token,
            original_order_token=original_order_token,
        )
    ).parsed
