from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_schedule_frequency import PaymentScheduleFrequency
from ...models.payment_schedule_page import PaymentSchedulePage
from ...models.payment_schedule_status import PaymentScheduleStatus
from ...models.retrieve_payment_schedules_sort_by import RetrievePaymentSchedulesSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    statuses: list[PaymentScheduleStatus] | Unset = UNSET,
    frequency: list[PaymentScheduleFrequency] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentSchedulesSortBy | Unset = RetrievePaymentSchedulesSortBy.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_statuses: list[str] | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = []
        for statuses_item_data in statuses:
            statuses_item = statuses_item_data.value
            json_statuses.append(statuses_item)

    params["statuses"] = json_statuses

    json_frequency: list[str] | Unset = UNSET
    if not isinstance(frequency, Unset):
        json_frequency = []
        for frequency_item_data in frequency:
            frequency_item = frequency_item_data.value
            json_frequency.append(frequency_item)

    params["frequency"] = json_frequency

    params["count"] = count

    params["start_index"] = start_index

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/paymentschedules".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaymentSchedulePage:
    if response.status_code == 200:
        response_200 = PaymentSchedulePage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentSchedulePage]:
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
    statuses: list[PaymentScheduleStatus] | Unset = UNSET,
    frequency: list[PaymentScheduleFrequency] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentSchedulesSortBy | Unset = RetrievePaymentSchedulesSortBy.VALUE_1,
) -> Response[Error | PaymentSchedulePage]:
    """List payment schedules

     Retrieve an array of payment schedules on a specific credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        statuses (list[PaymentScheduleStatus] | Unset):
        frequency (list[PaymentScheduleFrequency] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentSchedulesSortBy | Unset):  Default:
            RetrievePaymentSchedulesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentSchedulePage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statuses=statuses,
        frequency=frequency,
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
    statuses: list[PaymentScheduleStatus] | Unset = UNSET,
    frequency: list[PaymentScheduleFrequency] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentSchedulesSortBy | Unset = RetrievePaymentSchedulesSortBy.VALUE_1,
) -> Error | PaymentSchedulePage | None:
    """List payment schedules

     Retrieve an array of payment schedules on a specific credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        statuses (list[PaymentScheduleStatus] | Unset):
        frequency (list[PaymentScheduleFrequency] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentSchedulesSortBy | Unset):  Default:
            RetrievePaymentSchedulesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentSchedulePage
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        statuses=statuses,
        frequency=frequency,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    statuses: list[PaymentScheduleStatus] | Unset = UNSET,
    frequency: list[PaymentScheduleFrequency] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentSchedulesSortBy | Unset = RetrievePaymentSchedulesSortBy.VALUE_1,
) -> Response[Error | PaymentSchedulePage]:
    """List payment schedules

     Retrieve an array of payment schedules on a specific credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        statuses (list[PaymentScheduleStatus] | Unset):
        frequency (list[PaymentScheduleFrequency] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentSchedulesSortBy | Unset):  Default:
            RetrievePaymentSchedulesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentSchedulePage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statuses=statuses,
        frequency=frequency,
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
    statuses: list[PaymentScheduleStatus] | Unset = UNSET,
    frequency: list[PaymentScheduleFrequency] | Unset = UNSET,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentSchedulesSortBy | Unset = RetrievePaymentSchedulesSortBy.VALUE_1,
) -> Error | PaymentSchedulePage | None:
    """List payment schedules

     Retrieve an array of payment schedules on a specific credit account.

    This endpoint supports <</core-api/sorting-and-pagination, sorting and pagination>>.

    Args:
        account_token (str):
        statuses (list[PaymentScheduleStatus] | Unset):
        frequency (list[PaymentScheduleFrequency] | Unset):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentSchedulesSortBy | Unset):  Default:
            RetrievePaymentSchedulesSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentSchedulePage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            statuses=statuses,
            frequency=frequency,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
