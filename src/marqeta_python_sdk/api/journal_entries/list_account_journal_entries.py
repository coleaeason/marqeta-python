from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.journal_entries_page import JournalEntriesPage
from ...models.list_account_journal_entries_expand_item import ListAccountJournalEntriesExpandItem
from ...models.list_account_journal_entries_groups_item import ListAccountJournalEntriesGroupsItem
from ...models.list_account_journal_entries_sort_by import ListAccountJournalEntriesSortBy
from ...models.list_account_journal_entries_statuses_item import ListAccountJournalEntriesStatusesItem
from ...models.list_account_journal_entries_types_item import ListAccountJournalEntriesTypesItem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    start_impact_time: str | Unset = UNSET,
    end_impact_time: str | Unset = UNSET,
    start_created_time: str | Unset = UNSET,
    end_created_time: str | Unset = UNSET,
    statuses: list[ListAccountJournalEntriesStatusesItem] | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[ListAccountJournalEntriesGroupsItem] | Unset = UNSET,
    expand: list[ListAccountJournalEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountJournalEntriesSortBy | Unset = ListAccountJournalEntriesSortBy.VALUE_1,
    card_tokens: list[str] | Unset = UNSET,
    user_tokens: list[str] | Unset = UNSET,
    types: list[ListAccountJournalEntriesTypesItem] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["start_impact_time"] = start_impact_time

    params["end_impact_time"] = end_impact_time

    params["start_created_time"] = start_created_time

    params["end_created_time"] = end_created_time

    json_statuses: list[str] | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = []
        for statuses_item_data in statuses:
            statuses_item = statuses_item_data.value
            json_statuses.append(statuses_item)

    params["statuses"] = json_statuses

    params["detail_token"] = detail_token

    json_groups: list[str] | Unset = UNSET
    if not isinstance(groups, Unset):
        json_groups = []
        for groups_item_data in groups:
            groups_item = groups_item_data.value
            json_groups.append(groups_item)

    params["groups"] = json_groups

    json_expand: list[str] | Unset = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item = expand_item_data.value
            json_expand.append(expand_item)

    params["expand"] = json_expand

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_card_tokens: list[str] | Unset = UNSET
    if not isinstance(card_tokens, Unset):
        json_card_tokens = card_tokens

    params["card_tokens"] = json_card_tokens

    json_user_tokens: list[str] | Unset = UNSET
    if not isinstance(user_tokens, Unset):
        json_user_tokens = user_tokens

    params["user_tokens"] = json_user_tokens

    json_types: list[str] | Unset = UNSET
    if not isinstance(types, Unset):
        json_types = []
        for types_item_data in types:
            types_item = types_item_data.value
            json_types.append(types_item)

    params["types"] = json_types

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/journalentries".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | JournalEntriesPage:
    if response.status_code == 200:
        response_200 = JournalEntriesPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | JournalEntriesPage]:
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
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    start_impact_time: str | Unset = UNSET,
    end_impact_time: str | Unset = UNSET,
    start_created_time: str | Unset = UNSET,
    end_created_time: str | Unset = UNSET,
    statuses: list[ListAccountJournalEntriesStatusesItem] | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[ListAccountJournalEntriesGroupsItem] | Unset = UNSET,
    expand: list[ListAccountJournalEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountJournalEntriesSortBy | Unset = ListAccountJournalEntriesSortBy.VALUE_1,
    card_tokens: list[str] | Unset = UNSET,
    user_tokens: list[str] | Unset = UNSET,
    types: list[ListAccountJournalEntriesTypesItem] | Unset = UNSET,
) -> Response[Error | JournalEntriesPage]:
    """List account journal entries

     Retrieve an array of journal entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):
        end_date (str | Unset):
        start_impact_time (str | Unset):
        end_impact_time (str | Unset):
        start_created_time (str | Unset):
        end_created_time (str | Unset):
        statuses (list[ListAccountJournalEntriesStatusesItem] | Unset):
        detail_token (str | Unset):
        groups (list[ListAccountJournalEntriesGroupsItem] | Unset):
        expand (list[ListAccountJournalEntriesExpandItem] | Unset):
        sort_by (ListAccountJournalEntriesSortBy | Unset):  Default:
            ListAccountJournalEntriesSortBy.VALUE_1.
        card_tokens (list[str] | Unset):
        user_tokens (list[str] | Unset):
        types (list[ListAccountJournalEntriesTypesItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JournalEntriesPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        start_impact_time=start_impact_time,
        end_impact_time=end_impact_time,
        start_created_time=start_created_time,
        end_created_time=end_created_time,
        statuses=statuses,
        detail_token=detail_token,
        groups=groups,
        expand=expand,
        sort_by=sort_by,
        card_tokens=card_tokens,
        user_tokens=user_tokens,
        types=types,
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
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    start_impact_time: str | Unset = UNSET,
    end_impact_time: str | Unset = UNSET,
    start_created_time: str | Unset = UNSET,
    end_created_time: str | Unset = UNSET,
    statuses: list[ListAccountJournalEntriesStatusesItem] | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[ListAccountJournalEntriesGroupsItem] | Unset = UNSET,
    expand: list[ListAccountJournalEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountJournalEntriesSortBy | Unset = ListAccountJournalEntriesSortBy.VALUE_1,
    card_tokens: list[str] | Unset = UNSET,
    user_tokens: list[str] | Unset = UNSET,
    types: list[ListAccountJournalEntriesTypesItem] | Unset = UNSET,
) -> Error | JournalEntriesPage | None:
    """List account journal entries

     Retrieve an array of journal entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):
        end_date (str | Unset):
        start_impact_time (str | Unset):
        end_impact_time (str | Unset):
        start_created_time (str | Unset):
        end_created_time (str | Unset):
        statuses (list[ListAccountJournalEntriesStatusesItem] | Unset):
        detail_token (str | Unset):
        groups (list[ListAccountJournalEntriesGroupsItem] | Unset):
        expand (list[ListAccountJournalEntriesExpandItem] | Unset):
        sort_by (ListAccountJournalEntriesSortBy | Unset):  Default:
            ListAccountJournalEntriesSortBy.VALUE_1.
        card_tokens (list[str] | Unset):
        user_tokens (list[str] | Unset):
        types (list[ListAccountJournalEntriesTypesItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JournalEntriesPage
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        start_impact_time=start_impact_time,
        end_impact_time=end_impact_time,
        start_created_time=start_created_time,
        end_created_time=end_created_time,
        statuses=statuses,
        detail_token=detail_token,
        groups=groups,
        expand=expand,
        sort_by=sort_by,
        card_tokens=card_tokens,
        user_tokens=user_tokens,
        types=types,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    start_impact_time: str | Unset = UNSET,
    end_impact_time: str | Unset = UNSET,
    start_created_time: str | Unset = UNSET,
    end_created_time: str | Unset = UNSET,
    statuses: list[ListAccountJournalEntriesStatusesItem] | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[ListAccountJournalEntriesGroupsItem] | Unset = UNSET,
    expand: list[ListAccountJournalEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountJournalEntriesSortBy | Unset = ListAccountJournalEntriesSortBy.VALUE_1,
    card_tokens: list[str] | Unset = UNSET,
    user_tokens: list[str] | Unset = UNSET,
    types: list[ListAccountJournalEntriesTypesItem] | Unset = UNSET,
) -> Response[Error | JournalEntriesPage]:
    """List account journal entries

     Retrieve an array of journal entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):
        end_date (str | Unset):
        start_impact_time (str | Unset):
        end_impact_time (str | Unset):
        start_created_time (str | Unset):
        end_created_time (str | Unset):
        statuses (list[ListAccountJournalEntriesStatusesItem] | Unset):
        detail_token (str | Unset):
        groups (list[ListAccountJournalEntriesGroupsItem] | Unset):
        expand (list[ListAccountJournalEntriesExpandItem] | Unset):
        sort_by (ListAccountJournalEntriesSortBy | Unset):  Default:
            ListAccountJournalEntriesSortBy.VALUE_1.
        card_tokens (list[str] | Unset):
        user_tokens (list[str] | Unset):
        types (list[ListAccountJournalEntriesTypesItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JournalEntriesPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        start_impact_time=start_impact_time,
        end_impact_time=end_impact_time,
        start_created_time=start_created_time,
        end_created_time=end_created_time,
        statuses=statuses,
        detail_token=detail_token,
        groups=groups,
        expand=expand,
        sort_by=sort_by,
        card_tokens=card_tokens,
        user_tokens=user_tokens,
        types=types,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    start_impact_time: str | Unset = UNSET,
    end_impact_time: str | Unset = UNSET,
    start_created_time: str | Unset = UNSET,
    end_created_time: str | Unset = UNSET,
    statuses: list[ListAccountJournalEntriesStatusesItem] | Unset = UNSET,
    detail_token: str | Unset = UNSET,
    groups: list[ListAccountJournalEntriesGroupsItem] | Unset = UNSET,
    expand: list[ListAccountJournalEntriesExpandItem] | Unset = UNSET,
    sort_by: ListAccountJournalEntriesSortBy | Unset = ListAccountJournalEntriesSortBy.VALUE_1,
    card_tokens: list[str] | Unset = UNSET,
    user_tokens: list[str] | Unset = UNSET,
    types: list[ListAccountJournalEntriesTypesItem] | Unset = UNSET,
) -> Error | JournalEntriesPage | None:
    """List account journal entries

     Retrieve an array of journal entries on a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>> and <</core-
    api/object-expansion, object expansion>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        start_date (str | Unset):
        end_date (str | Unset):
        start_impact_time (str | Unset):
        end_impact_time (str | Unset):
        start_created_time (str | Unset):
        end_created_time (str | Unset):
        statuses (list[ListAccountJournalEntriesStatusesItem] | Unset):
        detail_token (str | Unset):
        groups (list[ListAccountJournalEntriesGroupsItem] | Unset):
        expand (list[ListAccountJournalEntriesExpandItem] | Unset):
        sort_by (ListAccountJournalEntriesSortBy | Unset):  Default:
            ListAccountJournalEntriesSortBy.VALUE_1.
        card_tokens (list[str] | Unset):
        user_tokens (list[str] | Unset):
        types (list[ListAccountJournalEntriesTypesItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JournalEntriesPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            count=count,
            start_index=start_index,
            start_date=start_date,
            end_date=end_date,
            start_impact_time=start_impact_time,
            end_impact_time=end_impact_time,
            start_created_time=start_created_time,
            end_created_time=end_created_time,
            statuses=statuses,
            detail_token=detail_token,
            groups=groups,
            expand=expand,
            sort_by=sort_by,
            card_tokens=card_tokens,
            user_tokens=user_tokens,
            types=types,
        )
    ).parsed
