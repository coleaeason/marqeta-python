from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_payment_sources_sort_by import ListPaymentSourcesSortBy
from ...models.payment_source_page import PaymentSourcePage
from ...models.payment_source_status_enum import PaymentSourceStatusEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListPaymentSourcesSortBy | Unset = ListPaymentSourcesSortBy.VALUE_1,
    statuses: list[PaymentSourceStatusEnum] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["account_token"] = account_token

    params["user_token"] = user_token

    params["business_token"] = business_token

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_statuses: list[str] | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = []
        for statuses_item_data in statuses:
            statuses_item = statuses_item_data.value
            json_statuses.append(statuses_item)

    params["statuses"] = json_statuses

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/paymentsources",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaymentSourcePage:
    if response.status_code == 200:
        response_200 = PaymentSourcePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentSourcePage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListPaymentSourcesSortBy | Unset = ListPaymentSourcesSortBy.VALUE_1,
    statuses: list[PaymentSourceStatusEnum] | Unset = UNSET,
) -> Response[Error | PaymentSourcePage]:
    """List payment sources

     Retrieve an array of payment sources.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListPaymentSourcesSortBy | Unset):  Default: ListPaymentSourcesSortBy.VALUE_1.
        statuses (list[PaymentSourceStatusEnum] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentSourcePage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        user_token=user_token,
        business_token=business_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListPaymentSourcesSortBy | Unset = ListPaymentSourcesSortBy.VALUE_1,
    statuses: list[PaymentSourceStatusEnum] | Unset = UNSET,
) -> Error | PaymentSourcePage | None:
    """List payment sources

     Retrieve an array of payment sources.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListPaymentSourcesSortBy | Unset):  Default: ListPaymentSourcesSortBy.VALUE_1.
        statuses (list[PaymentSourceStatusEnum] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentSourcePage
    """

    return sync_detailed(
        client=client,
        account_token=account_token,
        user_token=user_token,
        business_token=business_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListPaymentSourcesSortBy | Unset = ListPaymentSourcesSortBy.VALUE_1,
    statuses: list[PaymentSourceStatusEnum] | Unset = UNSET,
) -> Response[Error | PaymentSourcePage]:
    """List payment sources

     Retrieve an array of payment sources.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListPaymentSourcesSortBy | Unset):  Default: ListPaymentSourcesSortBy.VALUE_1.
        statuses (list[PaymentSourceStatusEnum] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentSourcePage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        user_token=user_token,
        business_token=business_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    account_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListPaymentSourcesSortBy | Unset = ListPaymentSourcesSortBy.VALUE_1,
    statuses: list[PaymentSourceStatusEnum] | Unset = UNSET,
) -> Error | PaymentSourcePage | None:
    """List payment sources

     Retrieve an array of payment sources.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListPaymentSourcesSortBy | Unset):  Default: ListPaymentSourcesSortBy.VALUE_1.
        statuses (list[PaymentSourceStatusEnum] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentSourcePage
    """

    return (
        await asyncio_detailed(
            client=client,
            account_token=account_token,
            user_token=user_token,
            business_token=business_token,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
            statuses=statuses,
        )
    ).parsed
