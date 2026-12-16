import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_refunds_sort_by import ListRefundsSortBy
from ...models.refund_status import RefundStatus
from ...models.refunds_page import RefundsPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRefundsSortBy | Unset = ListRefundsSortBy.VALUE_1,
    statuses: list[RefundStatus] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["start_date"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["end_date"] = json_end_date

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
        "url": "/accounts/{account_token}/refunds".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RefundsPage:
    if response.status_code == 200:
        response_200 = RefundsPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RefundsPage]:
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
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRefundsSortBy | Unset = ListRefundsSortBy.VALUE_1,
    statuses: list[RefundStatus] | Unset = UNSET,
) -> Response[Error | RefundsPage]:
    """List account refunds

     Use the `/credit/accounts/{account_token}/refunds` endpoint to retrieve an array of refunds on a
    credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRefundsSortBy | Unset):  Default: ListRefundsSortBy.VALUE_1.
        statuses (list[RefundStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefundsPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        start_date=start_date,
        end_date=end_date,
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
    account_token: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRefundsSortBy | Unset = ListRefundsSortBy.VALUE_1,
    statuses: list[RefundStatus] | Unset = UNSET,
) -> Error | RefundsPage | None:
    """List account refunds

     Use the `/credit/accounts/{account_token}/refunds` endpoint to retrieve an array of refunds on a
    credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRefundsSortBy | Unset):  Default: ListRefundsSortBy.VALUE_1.
        statuses (list[RefundStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefundsPage
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        start_date=start_date,
        end_date=end_date,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRefundsSortBy | Unset = ListRefundsSortBy.VALUE_1,
    statuses: list[RefundStatus] | Unset = UNSET,
) -> Response[Error | RefundsPage]:
    """List account refunds

     Use the `/credit/accounts/{account_token}/refunds` endpoint to retrieve an array of refunds on a
    credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRefundsSortBy | Unset):  Default: ListRefundsSortBy.VALUE_1.
        statuses (list[RefundStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefundsPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        start_date=start_date,
        end_date=end_date,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        statuses=statuses,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: ListRefundsSortBy | Unset = ListRefundsSortBy.VALUE_1,
    statuses: list[RefundStatus] | Unset = UNSET,
) -> Error | RefundsPage | None:
    """List account refunds

     Use the `/credit/accounts/{account_token}/refunds` endpoint to retrieve an array of refunds on a
    credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (ListRefundsSortBy | Unset):  Default: ListRefundsSortBy.VALUE_1.
        statuses (list[RefundStatus] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefundsPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            start_date=start_date,
            end_date=end_date,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
            statuses=statuses,
        )
    ).parsed
