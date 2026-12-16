from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.transaction_model_list_response import TransactionModelListResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    user_token: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_recurring: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["count"] = count

    params["start_index"] = start_index

    params["user_token"] = user_token

    params["start_date"] = start_date

    params["end_date"] = end_date

    params["is_recurring"] = is_recurring

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cards/{token}/transactions".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | TransactionModelListResponse | None:
    if response.status_code == 200:
        response_200 = TransactionModelListResponse.from_dict(response.json())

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
) -> Response[Any | TransactionModelListResponse]:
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
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    user_token: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_recurring: bool | Unset = UNSET,
) -> Response[Any | TransactionModelListResponse]:
    """Returns transactions for a specific card

    Args:
        token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        user_token (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_recurring (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TransactionModelListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        user_token=user_token,
        start_date=start_date,
        end_date=end_date,
        is_recurring=is_recurring,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    user_token: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_recurring: bool | Unset = UNSET,
) -> Any | TransactionModelListResponse | None:
    """Returns transactions for a specific card

    Args:
        token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        user_token (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_recurring (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TransactionModelListResponse
    """

    return sync_detailed(
        token=token,
        client=client,
        count=count,
        start_index=start_index,
        user_token=user_token,
        start_date=start_date,
        end_date=end_date,
        is_recurring=is_recurring,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    user_token: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_recurring: bool | Unset = UNSET,
) -> Response[Any | TransactionModelListResponse]:
    """Returns transactions for a specific card

    Args:
        token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        user_token (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_recurring (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TransactionModelListResponse]
    """

    kwargs = _get_kwargs(
        token=token,
        count=count,
        start_index=start_index,
        user_token=user_token,
        start_date=start_date,
        end_date=end_date,
        is_recurring=is_recurring,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    count: int | Unset = 10,
    start_index: int | Unset = 0,
    user_token: str | Unset = UNSET,
    start_date: str | Unset = UNSET,
    end_date: str | Unset = UNSET,
    is_recurring: bool | Unset = UNSET,
) -> Any | TransactionModelListResponse | None:
    """Returns transactions for a specific card

    Args:
        token (str):
        count (int | Unset):  Default: 10.
        start_index (int | Unset):  Default: 0.
        user_token (str | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        is_recurring (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TransactionModelListResponse
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            count=count,
            start_index=start_index,
            user_token=user_token,
            start_date=start_date,
            end_date=end_date,
            is_recurring=is_recurring,
        )
    ).parsed
