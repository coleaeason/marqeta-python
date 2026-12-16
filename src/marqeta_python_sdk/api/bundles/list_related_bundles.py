from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.bundle_resource_status import BundleResourceStatus
from ...models.bundle_response_page import BundleResponsePage
from ...models.error import Error
from ...models.list_related_bundles_sort_by import ListRelatedBundlesSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRelatedBundlesSortBy | Unset = ListRelatedBundlesSortBy.VALUE_1,
    status: list[BundleResourceStatus] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item = status_item_data.value
            json_status.append(status_item)

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/bundles/{token}/lineage".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BundleResponsePage | Error:
    if response.status_code == 200:
        response_200 = BundleResponsePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BundleResponsePage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRelatedBundlesSortBy | Unset = ListRelatedBundlesSortBy.VALUE_1,
    status: list[BundleResourceStatus] | Unset = UNSET,
) -> Response[BundleResponsePage | Error]:
    """List related bundles

     Retrieve an array of related product bundles.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRelatedBundlesSortBy | Unset):  Default: ListRelatedBundlesSortBy.VALUE_1.
        status (list[BundleResourceStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleResponsePage | Error]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRelatedBundlesSortBy | Unset = ListRelatedBundlesSortBy.VALUE_1,
    status: list[BundleResourceStatus] | Unset = UNSET,
) -> BundleResponsePage | Error | None:
    """List related bundles

     Retrieve an array of related product bundles.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRelatedBundlesSortBy | Unset):  Default: ListRelatedBundlesSortBy.VALUE_1.
        status (list[BundleResourceStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleResponsePage | Error
    """

    return sync_detailed(
        token=token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        status=status,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRelatedBundlesSortBy | Unset = ListRelatedBundlesSortBy.VALUE_1,
    status: list[BundleResourceStatus] | Unset = UNSET,
) -> Response[BundleResponsePage | Error]:
    """List related bundles

     Retrieve an array of related product bundles.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRelatedBundlesSortBy | Unset):  Default: ListRelatedBundlesSortBy.VALUE_1.
        status (list[BundleResourceStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BundleResponsePage | Error]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRelatedBundlesSortBy | Unset = ListRelatedBundlesSortBy.VALUE_1,
    status: list[BundleResourceStatus] | Unset = UNSET,
) -> BundleResponsePage | Error | None:
    """List related bundles

     Retrieve an array of related product bundles.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRelatedBundlesSortBy | Unset):  Default: ListRelatedBundlesSortBy.VALUE_1.
        status (list[BundleResourceStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BundleResponsePage | Error
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
            status=status,
        )
    ).parsed
