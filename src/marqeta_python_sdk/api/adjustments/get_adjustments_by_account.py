from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.account_adjustment_page import AccountAdjustmentPage
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/accounts/{account_token}/adjustments".format(
            account_token=quote(str(account_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> AccountAdjustmentPage | Error:
    if response.status_code == 200:
        response_200 = AccountAdjustmentPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountAdjustmentPage | Error]:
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
) -> Response[AccountAdjustmentPage | Error]:
    """List account adjustments

     Retrieve an array of adjustments for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAdjustmentPage | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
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
) -> AccountAdjustmentPage | Error | None:
    """List account adjustments

     Retrieve an array of adjustments for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAdjustmentPage | Error
    """

    return sync_detailed(
        account_token=account_token,
        client=client,
        count=count,
        start_index=start_index,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
) -> Response[AccountAdjustmentPage | Error]:
    """List account adjustments

     Retrieve an array of adjustments for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAdjustmentPage | Error]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        count=count,
        start_index=start_index,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
) -> AccountAdjustmentPage | Error | None:
    """List account adjustments

     Retrieve an array of adjustments for a credit account.

    This endpoint supports <</core-api/sorting-and-pagination, pagination>>.

    Args:
        account_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAdjustmentPage | Error
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            client=client,
            count=count,
            start_index=start_index,
        )
    ).parsed
