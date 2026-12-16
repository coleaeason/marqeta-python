from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_bundle_transitions_page import AccountBundleTransitionsPage
from ...models.error import Error
from ...models.list_account_bundle_transitions_sort_by import ListAccountBundleTransitionsSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountBundleTransitionsSortBy | Unset = ListAccountBundleTransitionsSortBy.VALUE_1,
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
        "url": "/accounts/{account_token}/bundletransitions".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountBundleTransitionsPage | Error:
    if response.status_code == 200:
        response_200 = AccountBundleTransitionsPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountBundleTransitionsPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountBundleTransitionsSortBy | Unset = ListAccountBundleTransitionsSortBy.VALUE_1,
) -> Response[AccountBundleTransitionsPage | Error]:
    """List account bundle transitions

     Retrieve an array of bundle transitions on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountBundleTransitionsSortBy | Unset):  Default:
            ListAccountBundleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountBundleTransitionsPage | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountBundleTransitionsSortBy | Unset = ListAccountBundleTransitionsSortBy.VALUE_1,
) -> AccountBundleTransitionsPage | Error | None:
    """List account bundle transitions

     Retrieve an array of bundle transitions on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountBundleTransitionsSortBy | Unset):  Default:
            ListAccountBundleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountBundleTransitionsPage | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountBundleTransitionsSortBy | Unset = ListAccountBundleTransitionsSortBy.VALUE_1,
) -> Response[AccountBundleTransitionsPage | Error]:
    """List account bundle transitions

     Retrieve an array of bundle transitions on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountBundleTransitionsSortBy | Unset):  Default:
            ListAccountBundleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountBundleTransitionsPage | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountBundleTransitionsSortBy | Unset = ListAccountBundleTransitionsSortBy.VALUE_1,
) -> AccountBundleTransitionsPage | Error | None:
    """List account bundle transitions

     Retrieve an array of bundle transitions on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountBundleTransitionsSortBy | Unset):  Default:
            ListAccountBundleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountBundleTransitionsPage | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
