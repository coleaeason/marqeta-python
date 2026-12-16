from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.direct_deposit_transition_list_response import DirectDepositTransitionListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int | Unset = 5,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    states: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["user_token"] = user_token

    params["business_token"] = business_token

    params["direct_deposit_token"] = direct_deposit_token

    params["start_index"] = start_index

    params["sort_by"] = sort_by

    params["states"] = states

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/directdeposits/transitions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DirectDepositTransitionListResponse | None:
    if response.status_code == 200:
        response_200 = DirectDepositTransitionListResponse.from_dict(response.json())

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
) -> Response[Any | DirectDepositTransitionListResponse]:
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
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    states: str | Unset = UNSET,
) -> Response[Any | DirectDepositTransitionListResponse]:
    """Returns a list of direct deposit transitions

    Args:
        count (int | Unset):  Default: 5.
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        states (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositTransitionListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        user_token=user_token,
        business_token=business_token,
        direct_deposit_token=direct_deposit_token,
        start_index=start_index,
        sort_by=sort_by,
        states=states,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    states: str | Unset = UNSET,
) -> Any | DirectDepositTransitionListResponse | None:
    """Returns a list of direct deposit transitions

    Args:
        count (int | Unset):  Default: 5.
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        states (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositTransitionListResponse
    """

    return sync_detailed(
        client=client,
        count=count,
        user_token=user_token,
        business_token=business_token,
        direct_deposit_token=direct_deposit_token,
        start_index=start_index,
        sort_by=sort_by,
        states=states,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    states: str | Unset = UNSET,
) -> Response[Any | DirectDepositTransitionListResponse]:
    """Returns a list of direct deposit transitions

    Args:
        count (int | Unset):  Default: 5.
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        states (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DirectDepositTransitionListResponse]
    """

    kwargs = _get_kwargs(
        count=count,
        user_token=user_token,
        business_token=business_token,
        direct_deposit_token=direct_deposit_token,
        start_index=start_index,
        sort_by=sort_by,
        states=states,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 5,
    user_token: str | Unset = UNSET,
    business_token: str | Unset = UNSET,
    direct_deposit_token: str | Unset = UNSET,
    start_index: int | Unset = 0,
    sort_by: str | Unset = "-createdTime",
    states: str | Unset = UNSET,
) -> Any | DirectDepositTransitionListResponse | None:
    """Returns a list of direct deposit transitions

    Args:
        count (int | Unset):  Default: 5.
        user_token (str | Unset):
        business_token (str | Unset):
        direct_deposit_token (str | Unset):
        start_index (int | Unset):  Default: 0.
        sort_by (str | Unset):  Default: '-createdTime'.
        states (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DirectDepositTransitionListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            user_token=user_token,
            business_token=business_token,
            direct_deposit_token=direct_deposit_token,
            start_index=start_index,
            sort_by=sort_by,
            states=states,
        )
    ).parsed
