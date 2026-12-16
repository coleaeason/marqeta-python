from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_products_sort_by import ListProductsSortBy
from ...models.products_page import ProductsPage
from ...models.resource_status import ResourceStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: list[ResourceStatus] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductsSortBy | Unset = ListProductsSortBy.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item = status_item_data.value
            json_status.append(status_item)

    params["status"] = json_status

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/products",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ProductsPage:
    if response.status_code == 200:
        response_200 = ProductsPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ProductsPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ResourceStatus] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductsSortBy | Unset = ListProductsSortBy.VALUE_1,
) -> Response[Error | ProductsPage]:
    """List credit products

     Retrieve an array of credit products.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        status (list[ResourceStatus] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductsSortBy | Unset):  Default: ListProductsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProductsPage]
    """

    kwargs = _get_kwargs(
        status=status,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: list[ResourceStatus] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductsSortBy | Unset = ListProductsSortBy.VALUE_1,
) -> Error | ProductsPage | None:
    """List credit products

     Retrieve an array of credit products.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        status (list[ResourceStatus] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductsSortBy | Unset):  Default: ListProductsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProductsPage
    """

    return sync_detailed(
        client=client,
        status=status,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: list[ResourceStatus] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductsSortBy | Unset = ListProductsSortBy.VALUE_1,
) -> Response[Error | ProductsPage]:
    """List credit products

     Retrieve an array of credit products.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        status (list[ResourceStatus] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductsSortBy | Unset):  Default: ListProductsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProductsPage]
    """

    kwargs = _get_kwargs(
        status=status,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: list[ResourceStatus] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductsSortBy | Unset = ListProductsSortBy.VALUE_1,
) -> Error | ProductsPage | None:
    """List credit products

     Retrieve an array of credit products.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        status (list[ResourceStatus] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductsSortBy | Unset):  Default: ListProductsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProductsPage
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
