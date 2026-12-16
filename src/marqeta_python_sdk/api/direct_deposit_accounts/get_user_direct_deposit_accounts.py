from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.direct_deposit_account_list_response import DirectDepositAccountListResponse
from ...models.get_user_direct_deposit_accounts_state import GetUserDirectDepositAccountsState
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
    state: GetUserDirectDepositAccountsState | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state.value

    params["state"] = json_state

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/depositaccounts/user/{token}".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DirectDepositAccountListResponse | None:
    if response.status_code == 200:
        response_200 = DirectDepositAccountListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DirectDepositAccountListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
    state: GetUserDirectDepositAccountsState | Unset = UNSET,
) -> Response[Any | DirectDepositAccountListResponse]:
    """List all specific direct deposit accounts.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        state (GetUserDirectDepositAccountsState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositAccountListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        state=state,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
    state: GetUserDirectDepositAccountsState | Unset = UNSET,
) -> Any | DirectDepositAccountListResponse | None:
    """List all specific direct deposit accounts.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        state (GetUserDirectDepositAccountsState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositAccountListResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        state=state,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
    state: GetUserDirectDepositAccountsState | Unset = UNSET,
) -> Response[Any | DirectDepositAccountListResponse]:
    """List all specific direct deposit accounts.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        state (GetUserDirectDepositAccountsState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositAccountListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        sort_by=sort_by,
        state=state,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-lastModifiedTime",
    state: GetUserDirectDepositAccountsState | Unset = UNSET,
) -> Any | DirectDepositAccountListResponse | None:
    """List all specific direct deposit accounts.

    Args:
        token (str):
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-lastModifiedTime'.
        state (GetUserDirectDepositAccountsState | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositAccountListResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            count=count,
            start_index=start_index,
            sort_by=sort_by,
            state=state,
        )
    ).parsed
