from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.accounts_page import AccountsPage
from ...models.error import Error
from ...models.list_accounts_sort_by import ListAccountsSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    card_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountsSortBy | Unset = ListAccountsSortBy.VALUE_1,
    light_response: bool | Unset = False,
    secured_account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["card_token"] = card_token

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params["light_response"] = light_response

    params["secured_account_token"] = secured_account_token

    params["user_token"] = user_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountsPage | Error:
    if response.status_code == 200:
        response_200 = AccountsPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountsPage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    card_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountsSortBy | Unset = ListAccountsSortBy.VALUE_1,
    light_response: bool | Unset = False,
    secured_account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> Response[AccountsPage | Error]:
    """List accounts

     Retrieve an array of credit accounts.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        card_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountsSortBy | Unset):  Default: ListAccountsSortBy.VALUE_1.
        light_response (bool | Unset):  Default: False.
        secured_account_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountsPage | Error]
    """

    kwargs = _get_kwargs(
        card_token=card_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        light_response=light_response,
        secured_account_token=secured_account_token,
        user_token=user_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    card_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountsSortBy | Unset = ListAccountsSortBy.VALUE_1,
    light_response: bool | Unset = False,
    secured_account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> AccountsPage | Error | None:
    """List accounts

     Retrieve an array of credit accounts.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        card_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountsSortBy | Unset):  Default: ListAccountsSortBy.VALUE_1.
        light_response (bool | Unset):  Default: False.
        secured_account_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountsPage | Error
    """

    return sync_detailed(
        client=client,
        card_token=card_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        light_response=light_response,
        secured_account_token=secured_account_token,
        user_token=user_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    card_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountsSortBy | Unset = ListAccountsSortBy.VALUE_1,
    light_response: bool | Unset = False,
    secured_account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> Response[AccountsPage | Error]:
    """List accounts

     Retrieve an array of credit accounts.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        card_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountsSortBy | Unset):  Default: ListAccountsSortBy.VALUE_1.
        light_response (bool | Unset):  Default: False.
        secured_account_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountsPage | Error]
    """

    kwargs = _get_kwargs(
        card_token=card_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        light_response=light_response,
        secured_account_token=secured_account_token,
        user_token=user_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    card_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListAccountsSortBy | Unset = ListAccountsSortBy.VALUE_1,
    light_response: bool | Unset = False,
    secured_account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> AccountsPage | Error | None:
    """List accounts

     Retrieve an array of credit accounts.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        card_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListAccountsSortBy | Unset):  Default: ListAccountsSortBy.VALUE_1.
        light_response (bool | Unset):  Default: False.
        secured_account_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountsPage | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            card_token=card_token,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
            light_response=light_response,
            secured_account_token=secured_account_token,
            user_token=user_token,
        )
    ).parsed
