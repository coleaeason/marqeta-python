from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_product_policies_sort_by import ListProductPoliciesSortBy
from ...models.policies_product_page import PoliciesProductPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductPoliciesSortBy | Unset = ListProductPoliciesSortBy.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/policies/products",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PoliciesProductPage:
    if response.status_code == 200:
        response_200 = PoliciesProductPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PoliciesProductPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductPoliciesSortBy | Unset = ListProductPoliciesSortBy.VALUE_1,
) -> Response[Error | PoliciesProductPage]:
    """List credit product policies

     Retrieve an array of existing credit product policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductPoliciesSortBy | Unset):  Default: ListProductPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PoliciesProductPage]
    """

    kwargs = _get_kwargs(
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
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductPoliciesSortBy | Unset = ListProductPoliciesSortBy.VALUE_1,
) -> Error | PoliciesProductPage | None:
    """List credit product policies

     Retrieve an array of existing credit product policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductPoliciesSortBy | Unset):  Default: ListProductPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PoliciesProductPage
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductPoliciesSortBy | Unset = ListProductPoliciesSortBy.VALUE_1,
) -> Response[Error | PoliciesProductPage]:
    """List credit product policies

     Retrieve an array of existing credit product policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductPoliciesSortBy | Unset):  Default: ListProductPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PoliciesProductPage]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListProductPoliciesSortBy | Unset = ListProductPoliciesSortBy.VALUE_1,
) -> Error | PoliciesProductPage | None:
    """List credit product policies

     Retrieve an array of existing credit product policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListProductPoliciesSortBy | Unset):  Default: ListProductPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PoliciesProductPage
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
