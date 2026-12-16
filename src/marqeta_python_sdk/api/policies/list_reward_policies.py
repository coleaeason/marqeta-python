from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_reward_policies_sort_by import ListRewardPoliciesSortBy
from ...models.policy_reward_page import PolicyRewardPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRewardPoliciesSortBy | Unset = ListRewardPoliciesSortBy.VALUE_1,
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
        "url": "/policies/rewards",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PolicyRewardPage:
    if response.status_code == 200:
        response_200 = PolicyRewardPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PolicyRewardPage]:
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
    sort_by: ListRewardPoliciesSortBy | Unset = ListRewardPoliciesSortBy.VALUE_1,
) -> Response[Error | PolicyRewardPage]:
    """List reward policies

     Retrieve an array of reward policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRewardPoliciesSortBy | Unset):  Default: ListRewardPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyRewardPage]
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
    sort_by: ListRewardPoliciesSortBy | Unset = ListRewardPoliciesSortBy.VALUE_1,
) -> Error | PolicyRewardPage | None:
    """List reward policies

     Retrieve an array of reward policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRewardPoliciesSortBy | Unset):  Default: ListRewardPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyRewardPage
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
    sort_by: ListRewardPoliciesSortBy | Unset = ListRewardPoliciesSortBy.VALUE_1,
) -> Response[Error | PolicyRewardPage]:
    """List reward policies

     Retrieve an array of reward policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRewardPoliciesSortBy | Unset):  Default: ListRewardPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyRewardPage]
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
    sort_by: ListRewardPoliciesSortBy | Unset = ListRewardPoliciesSortBy.VALUE_1,
) -> Error | PolicyRewardPage | None:
    """List reward policies

     Retrieve an array of reward policies.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRewardPoliciesSortBy | Unset):  Default: ListRewardPoliciesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyRewardPage
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
