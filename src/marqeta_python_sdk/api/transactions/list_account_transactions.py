import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_transaction_page_response import AccountTransactionPageResponse
from ...models.list_account_transactions_status import ListAccountTransactionsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    count: int | Unset = 20,
    start_index: int | Unset = 0,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListAccountTransactionsStatus | Unset = UNSET,
    card_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["start_date"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["end_date"] = json_end_date

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["card_token"] = card_token

    params["user_token"] = user_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/transactions".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountTransactionPageResponse | None:
    if response.status_code == 200:
        response_200 = AccountTransactionPageResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountTransactionPageResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 20,
    start_index: int | Unset = 0,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListAccountTransactionsStatus | Unset = UNSET,
    card_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> Response[AccountTransactionPageResponse]:
    """List account transactions

     Retrieve an array of transactions on a credit account.

    Args:
        account_token (str):
        count (int | Unset):  Default: 20.
        start_index (int | Unset):  Default: 0.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListAccountTransactionsStatus | Unset):
        card_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountTransactionPageResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        status=status,
        card_token=card_token,
        user_token=user_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 20,
    start_index: int | Unset = 0,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListAccountTransactionsStatus | Unset = UNSET,
    card_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> AccountTransactionPageResponse | None:
    """List account transactions

     Retrieve an array of transactions on a credit account.

    Args:
        account_token (str):
        count (int | Unset):  Default: 20.
        start_index (int | Unset):  Default: 0.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListAccountTransactionsStatus | Unset):
        card_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountTransactionPageResponse
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        status=status,
        card_token=card_token,
        user_token=user_token,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 20,
    start_index: int | Unset = 0,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListAccountTransactionsStatus | Unset = UNSET,
    card_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> Response[AccountTransactionPageResponse]:
    """List account transactions

     Retrieve an array of transactions on a credit account.

    Args:
        account_token (str):
        count (int | Unset):  Default: 20.
        start_index (int | Unset):  Default: 0.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListAccountTransactionsStatus | Unset):
        card_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountTransactionPageResponse]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
        start_date=start_date,
        end_date=end_date,
        status=status,
        card_token=card_token,
        user_token=user_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 20,
    start_index: int | Unset = 0,
    start_date: datetime.date | Unset = UNSET,
    end_date: datetime.date | Unset = UNSET,
    status: ListAccountTransactionsStatus | Unset = UNSET,
    card_token: str | Unset = UNSET,
    user_token: str | Unset = UNSET,
) -> AccountTransactionPageResponse | None:
    """List account transactions

     Retrieve an array of transactions on a credit account.

    Args:
        account_token (str):
        count (int | Unset):  Default: 20.
        start_index (int | Unset):  Default: 0.
        start_date (datetime.date | Unset):
        end_date (datetime.date | Unset):
        status (ListAccountTransactionsStatus | Unset):
        card_token (str | Unset):
        user_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountTransactionPageResponse
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            count=count,
            start_index=start_index,
            start_date=start_date,
            end_date=end_date,
            status=status,
            card_token=card_token,
            user_token=user_token,
        )
    ).parsed
