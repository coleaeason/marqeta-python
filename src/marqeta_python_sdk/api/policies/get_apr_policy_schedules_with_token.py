from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_apr_policy_schedules_with_token_sort_by import GetAprPolicySchedulesWithTokenSortBy
from ...models.policy_aprs_page import PolicyAprsPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: GetAprPolicySchedulesWithTokenSortBy | Unset = GetAprPolicySchedulesWithTokenSortBy.VALUE_1,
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
        "url": "/policies/aprs/{token}/schedule".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PolicyAprsPage:
    if response.status_code == 200:
        response_200 = PolicyAprsPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PolicyAprsPage]:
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
    sort_by: GetAprPolicySchedulesWithTokenSortBy | Unset = GetAprPolicySchedulesWithTokenSortBy.VALUE_1,
) -> Response[Error | PolicyAprsPage]:
    """List APR schedules

     Retrieve an array of the historic annual percentage rate (APR) schedules on a specific APR policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetAprPolicySchedulesWithTokenSortBy | Unset):  Default:
            GetAprPolicySchedulesWithTokenSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyAprsPage]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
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
    sort_by: GetAprPolicySchedulesWithTokenSortBy | Unset = GetAprPolicySchedulesWithTokenSortBy.VALUE_1,
) -> Error | PolicyAprsPage | None:
    """List APR schedules

     Retrieve an array of the historic annual percentage rate (APR) schedules on a specific APR policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetAprPolicySchedulesWithTokenSortBy | Unset):  Default:
            GetAprPolicySchedulesWithTokenSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyAprsPage
    """

    return sync_detailed(
        token=token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: GetAprPolicySchedulesWithTokenSortBy | Unset = GetAprPolicySchedulesWithTokenSortBy.VALUE_1,
) -> Response[Error | PolicyAprsPage]:
    """List APR schedules

     Retrieve an array of the historic annual percentage rate (APR) schedules on a specific APR policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetAprPolicySchedulesWithTokenSortBy | Unset):  Default:
            GetAprPolicySchedulesWithTokenSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PolicyAprsPage]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: GetAprPolicySchedulesWithTokenSortBy | Unset = GetAprPolicySchedulesWithTokenSortBy.VALUE_1,
) -> Error | PolicyAprsPage | None:
    """List APR schedules

     Retrieve an array of the historic annual percentage rate (APR) schedules on a specific APR policy.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (GetAprPolicySchedulesWithTokenSortBy | Unset):  Default:
            GetAprPolicySchedulesWithTokenSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PolicyAprsPage
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
