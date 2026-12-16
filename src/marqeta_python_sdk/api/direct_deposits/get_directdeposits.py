from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.direct_deposit_list_response import DirectDepositListResponse
from ...models.get_directdeposits_direct_deposit_state import GetDirectdepositsDirectDepositState
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    reversed_after_grace_period: bool | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_state: GetDirectdepositsDirectDepositState | Unset = UNSET,
    start_settlement_date: str | Unset = UNSET,
    end_settlement_date: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["reversed_after_grace_period"] = reversed_after_grace_period

    params["user_token"] = user_token

    params["business_token"] = business_token

    json_direct_deposit_state: str | Unset = UNSET
    if not isinstance(direct_deposit_state, Unset):
        json_direct_deposit_state = direct_deposit_state.value

    params["direct_deposit_state"] = json_direct_deposit_state

    params["start_settlement_date"] = start_settlement_date

    params["end_settlement_date"] = end_settlement_date

    params["sort_by"] = sort_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/directdeposits",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DirectDepositListResponse | None:
    if response.status_code == 200:
        response_200 = DirectDepositListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DirectDepositListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    reversed_after_grace_period: bool | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_state: GetDirectdepositsDirectDepositState | Unset = UNSET,
    start_settlement_date: str | Unset = UNSET,
    end_settlement_date: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | DirectDepositListResponse]:
    """Lists all direct deposits

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        reversed_after_grace_period (bool | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_state (GetDirectdepositsDirectDepositState | Unset):
        start_settlement_date (str | Unset):
        end_settlement_date (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        reversed_after_grace_period=reversed_after_grace_period,
        user_token=user_token,
        business_token=business_token,
        direct_deposit_state=direct_deposit_state,
        start_settlement_date=start_settlement_date,
        end_settlement_date=end_settlement_date,
        sort_by=sort_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    reversed_after_grace_period: bool | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_state: GetDirectdepositsDirectDepositState | Unset = UNSET,
    start_settlement_date: str | Unset = UNSET,
    end_settlement_date: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | DirectDepositListResponse | None:
    """Lists all direct deposits

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        reversed_after_grace_period (bool | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_state (GetDirectdepositsDirectDepositState | Unset):
        start_settlement_date (str | Unset):
        end_settlement_date (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        start_index=start_index,
        reversed_after_grace_period=reversed_after_grace_period,
        user_token=user_token,
        business_token=business_token,
        direct_deposit_state=direct_deposit_state,
        start_settlement_date=start_settlement_date,
        end_settlement_date=end_settlement_date,
        sort_by=sort_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    reversed_after_grace_period: bool | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_state: GetDirectdepositsDirectDepositState | Unset = UNSET,
    start_settlement_date: str | Unset = UNSET,
    end_settlement_date: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Response[Any | DirectDepositListResponse]:
    """Lists all direct deposits

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        reversed_after_grace_period (bool | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_state (GetDirectdepositsDirectDepositState | Unset):
        start_settlement_date (str | Unset):
        end_settlement_date (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        start_index=start_index,
        reversed_after_grace_period=reversed_after_grace_period,
        user_token=user_token,
        business_token=business_token,
        direct_deposit_state=direct_deposit_state,
        start_settlement_date=start_settlement_date,
        end_settlement_date=end_settlement_date,
        sort_by=sort_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    start_index: int | Unset = 0,
    reversed_after_grace_period: bool | Unset = UNSET,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_state: GetDirectdepositsDirectDepositState | Unset = UNSET,
    start_settlement_date: str | Unset = UNSET,
    end_settlement_date: str | Unset = UNSET,
    sort_by: str | Unset = "-lastModifiedTime",
) -> Any | DirectDepositListResponse | None:
    """Lists all direct deposits

    Args:
        count (int | Unset):  Default: 5.
        start_index (int | Unset):  Default: 0.
        reversed_after_grace_period (bool | Unset):
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_state (GetDirectdepositsDirectDepositState | Unset):
        start_settlement_date (str | Unset):
        end_settlement_date (str | Unset):
        sort_by (str | Unset):  Default: '-lastModifiedTime'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            start_index=start_index,
            reversed_after_grace_period=reversed_after_grace_period,
            user_token=user_token,
            business_token=business_token,
            direct_deposit_state=direct_deposit_state,
            start_settlement_date=start_settlement_date,
            end_settlement_date=end_settlement_date,
            sort_by=sort_by,
        )
    ).parsed
