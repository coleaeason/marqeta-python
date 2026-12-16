from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_schedule_transition_page import PaymentScheduleTransitionPage
from ...models.retrieve_payment_schedule_transitions_sort_by import RetrievePaymentScheduleTransitionsSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    payment_schedule_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentScheduleTransitionsSortBy | Unset = RetrievePaymentScheduleTransitionsSortBy.VALUE_1,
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
        "url": "/accounts/{account_token}/paymentschedules/{payment_schedule_token}/transitions".format(
            account_token=quote(str(account_token), safe=""),
            payment_schedule_token=quote(str(payment_schedule_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaymentScheduleTransitionPage:
    if response.status_code == 200:
        response_200 = PaymentScheduleTransitionPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaymentScheduleTransitionPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentScheduleTransitionsSortBy | Unset = RetrievePaymentScheduleTransitionsSortBy.VALUE_1,
) -> Response[Error | PaymentScheduleTransitionPage]:
    """Retrieve payment schedule transitions

     Retrieve an array of payment schedule transitions on a specific credit account.

    Args:
        account_token (str):
        payment_schedule_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentScheduleTransitionsSortBy | Unset):  Default:
            RetrievePaymentScheduleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentScheduleTransitionPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_schedule_token=payment_schedule_token,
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
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentScheduleTransitionsSortBy | Unset = RetrievePaymentScheduleTransitionsSortBy.VALUE_1,
) -> Error | PaymentScheduleTransitionPage | None:
    """Retrieve payment schedule transitions

     Retrieve an array of payment schedule transitions on a specific credit account.

    Args:
        account_token (str):
        payment_schedule_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentScheduleTransitionsSortBy | Unset):  Default:
            RetrievePaymentScheduleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentScheduleTransitionPage
    """

    return sync_detailed(
        account_token=account_token,
        payment_schedule_token=payment_schedule_token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentScheduleTransitionsSortBy | Unset = RetrievePaymentScheduleTransitionsSortBy.VALUE_1,
) -> Response[Error | PaymentScheduleTransitionPage]:
    """Retrieve payment schedule transitions

     Retrieve an array of payment schedule transitions on a specific credit account.

    Args:
        account_token (str):
        payment_schedule_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentScheduleTransitionsSortBy | Unset):  Default:
            RetrievePaymentScheduleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentScheduleTransitionPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        payment_schedule_token=payment_schedule_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    payment_schedule_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrievePaymentScheduleTransitionsSortBy | Unset = RetrievePaymentScheduleTransitionsSortBy.VALUE_1,
) -> Error | PaymentScheduleTransitionPage | None:
    """Retrieve payment schedule transitions

     Retrieve an array of payment schedule transitions on a specific credit account.

    Args:
        account_token (str):
        payment_schedule_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrievePaymentScheduleTransitionsSortBy | Unset):  Default:
            RetrievePaymentScheduleTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentScheduleTransitionPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            payment_schedule_token=payment_schedule_token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
