from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.refund_transitions_page import RefundTransitionsPage
from ...models.retrieve_refund_transitions_sort_by import RetrieveRefundTransitionsSortBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_token: str,
    refund_token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrieveRefundTransitionsSortBy | Unset = RetrieveRefundTransitionsSortBy.VALUE_1,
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
        "url": "/accounts/{account_token}/refunds/{refund_token}/transitions".format(
            account_token=quote(str(account_token), safe=""),
            refund_token=quote(str(refund_token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RefundTransitionsPage:
    if response.status_code == 200:
        response_200 = RefundTransitionsPage.from_dict(response.json())

        return response_200

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | RefundTransitionsPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrieveRefundTransitionsSortBy | Unset = RetrieveRefundTransitionsSortBy.VALUE_1,
) -> Response[Error | RefundTransitionsPage]:
    """List transitions associated with a refund

     Retrieve a list of transitions associated with the refund.

    Args:
        account_token (str):
        refund_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrieveRefundTransitionsSortBy | Unset):  Default:
            RetrieveRefundTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefundTransitionsPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        refund_token=refund_token,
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
    refund_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrieveRefundTransitionsSortBy | Unset = RetrieveRefundTransitionsSortBy.VALUE_1,
) -> Error | RefundTransitionsPage | None:
    """List transitions associated with a refund

     Retrieve a list of transitions associated with the refund.

    Args:
        account_token (str):
        refund_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrieveRefundTransitionsSortBy | Unset):  Default:
            RetrieveRefundTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefundTransitionsPage
    """

    return sync_detailed(
        account_token=account_token,
        refund_token=refund_token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrieveRefundTransitionsSortBy | Unset = RetrieveRefundTransitionsSortBy.VALUE_1,
) -> Response[Error | RefundTransitionsPage]:
    """List transitions associated with a refund

     Retrieve a list of transitions associated with the refund.

    Args:
        account_token (str):
        refund_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrieveRefundTransitionsSortBy | Unset):  Default:
            RetrieveRefundTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RefundTransitionsPage]
    """

    kwargs = _get_kwargs(
        account_token=account_token,
        refund_token=refund_token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_token: str,
    refund_token: str,
    *,
    client: AuthenticatedClient,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: RetrieveRefundTransitionsSortBy | Unset = RetrieveRefundTransitionsSortBy.VALUE_1,
) -> Error | RefundTransitionsPage | None:
    """List transitions associated with a refund

     Retrieve a list of transitions associated with the refund.

    Args:
        account_token (str):
        refund_token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (RetrieveRefundTransitionsSortBy | Unset):  Default:
            RetrieveRefundTransitionsSortBy.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RefundTransitionsPage
    """

    return (
        await asyncio_detailed(
            account_token=account_token,
            refund_token=refund_token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
        )
    ).parsed
