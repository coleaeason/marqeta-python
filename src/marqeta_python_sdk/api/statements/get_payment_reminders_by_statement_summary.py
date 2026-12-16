from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_payment_reminders_by_statement_summary_sort_by import GetPaymentRemindersByStatementSummarySortBy
from ...models.payment_reminder_page import PaymentReminderPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    statement_summary_token: str,
    *,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: GetPaymentRemindersByStatementSummarySortBy | Unset = GetPaymentRemindersByStatementSummarySortBy.VALUE_1,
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
        "url": "/accounts/{account_token}/statements/{statement_summary_token}/paymentreminders/".format(
            account_token=quote(str(account_token), safe=""),
            statement_summary_token=quote(str(statement_summary_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaymentReminderPage:
    if response.status_code == 200:
        response_200 = PaymentReminderPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentReminderPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: GetPaymentRemindersByStatementSummarySortBy | Unset = GetPaymentRemindersByStatementSummarySortBy.VALUE_1,
) -> Response[Error | PaymentReminderPage]:
    """List payment reminders by statement summary

     Retrieve an array of payment reminder details for a specific statement summary token.

    Args:
        account_token (str):
        statement_summary_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (GetPaymentRemindersByStatementSummarySortBy | Unset):  Default:
            GetPaymentRemindersByStatementSummarySortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentReminderPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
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
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: GetPaymentRemindersByStatementSummarySortBy | Unset = GetPaymentRemindersByStatementSummarySortBy.VALUE_1,
) -> Error | PaymentReminderPage | None:
    """List payment reminders by statement summary

     Retrieve an array of payment reminder details for a specific statement summary token.

    Args:
        account_token (str):
        statement_summary_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (GetPaymentRemindersByStatementSummarySortBy | Unset):  Default:
            GetPaymentRemindersByStatementSummarySortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentReminderPage
    """

    return sync_detailed(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: GetPaymentRemindersByStatementSummarySortBy | Unset = GetPaymentRemindersByStatementSummarySortBy.VALUE_1,
) -> Response[Error | PaymentReminderPage]:
    """List payment reminders by statement summary

     Retrieve an array of payment reminder details for a specific statement summary token.

    Args:
        account_token (str):
        statement_summary_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (GetPaymentRemindersByStatementSummarySortBy | Unset):  Default:
            GetPaymentRemindersByStatementSummarySortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentReminderPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        statement_summary_token=statement_summary_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    statement_summary_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    sort_by: GetPaymentRemindersByStatementSummarySortBy | Unset = GetPaymentRemindersByStatementSummarySortBy.VALUE_1,
) -> Error | PaymentReminderPage | None:
    """List payment reminders by statement summary

     Retrieve an array of payment reminder details for a specific statement summary token.

    Args:
        account_token (str):
        statement_summary_token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        sort_by (GetPaymentRemindersByStatementSummarySortBy | Unset):  Default:
            GetPaymentRemindersByStatementSummarySortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentReminderPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            statement_summary_token=statement_summary_token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
